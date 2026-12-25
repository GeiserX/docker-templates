#!/usr/bin/env python3
"""Check that every Unraid template in this repo names an image its registry offers.

Usage: python3 scripts/check_templates.py [template.xml ...]

A template fails when it:
  - is not valid XML,
  - names an image with no tag, or with the `latest` tag,
  - names a tag that does not exist, is not public, or has no linux/amd64 build.

Exit codes:
  0  every template was checked and is fine
  1  at least one template breaks a rule
  2  no rule is broken, but a registry did not answer, so something was not checked

The check reads what the registry says about an image. It does not download the layers.
A registry that does not answer is never reported as success or as a missing tag.
Only the Python standard library is used, and every request is anonymous.
"""

import http.client
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Templates allowed to break one rule, each with the reason. Add an entry only for a
# template this repo must keep as it is. An entry that is no longer needed is an error,
# so the list cannot go stale. Rules: "tag" (no tag or `latest`), "image" (cannot be pulled).
# Example: ("name.xml", "tag"): "why it must stay like this",
EXCEPTIONS: dict[tuple[str, str], str] = {}

PLATFORM = ("linux", "amd64")
ATTEMPTS = 4
TIMEOUT = 20
ACCEPT = ", ".join(
    [
        "application/vnd.oci.image.index.v1+json",
        "application/vnd.docker.distribution.manifest.list.v2+json",
        "application/vnd.oci.image.manifest.v1+json",
        "application/vnd.docker.distribution.manifest.v2+json",
    ]
)


# The grammar Docker uses for image names. Without it, "name:1.0#x" is looked up as "name:1.0".
IMAGE = re.compile(
    r"(?:(?:localhost(?::[0-9]+)?|[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+(?::[0-9]+)?|[A-Za-z0-9-]+:[0-9]+)/)?"
    r"[a-z0-9]+(?:(?:[._]|__|-+)[a-z0-9]+)*(?:/[a-z0-9]+(?:(?:[._]|__|-+)[a-z0-9]+)*)*"
    r"(?::[A-Za-z0-9_][A-Za-z0-9_.-]{0,127})?"
    r"(?:@sha256:[0-9a-f]{64})?"
)


class Broken(Exception):
    """The registry answered, and the image cannot be used."""


class Unchecked(Exception):
    """The registry gave no usable answer, so nothing is known about the image."""


def fetch(url, token=None):
    """Return (status, headers, body) for any answer that settles the question."""
    error = "no attempt made"
    for attempt in range(ATTEMPTS):
        if attempt:
            time.sleep(2**attempt)
        try:
            request = urllib.request.Request(url, headers={"Accept": ACCEPT})
            if token:
                # Registries redirect blobs to another host, which must not get the token.
                request.add_unredirected_header("Authorization", f"Bearer {token}")
            with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
                return response.status, response.headers, response.read()
        except urllib.error.HTTPError as exc:
            if exc.code in (401, 403, 404):
                return exc.code, exc.headers, b""
            error = f"HTTP {exc.code}"  # 429 and 5xx say nothing about the image
        except (OSError, http.client.HTTPException) as exc:
            error = str(getattr(exc, "reason", None) or exc or type(exc).__name__)
    raise Unchecked(f"{urllib.parse.urlsplit(url).netloc}: {error}")


def parse_json(body, url):
    try:
        data = json.loads(body)
    except ValueError:
        data = None
    if not isinstance(data, dict):
        raise Unchecked(f"{urllib.parse.urlsplit(url).netloc}: the answer is not a JSON object")
    return data


def split_image(image):
    """Split an image reference into (registry host, repository, tag, digest)."""
    name, _, digest = image.partition("@")
    head, slash, last = name.rpartition("/")
    last, _, tag = last.partition(":")
    name = head + slash + last
    first, slash, rest = name.partition("/")
    if slash and ("." in first or ":" in first or first == "localhost"):
        host, repo = first, rest
    else:
        host, repo = "docker.io", name
    if host in ("docker.io", "index.docker.io"):
        host = "registry-1.docker.io"
        repo = repo if "/" in repo else f"library/{repo}"
    return host, repo, tag, digest


class Registry:
    def __init__(self, host, repo):
        self.base = f"https://{host}/v2/{repo}"
        self.repo = repo
        self.token = None

    def get(self, path):
        """GET a path of this repository, with an anonymous token if one is asked for."""
        url = f"{self.base}/{path}"
        status, headers, body = fetch(url, self.token)
        if status == 401 and self.token is None:
            self.token = self._anonymous_token(headers.get("WWW-Authenticate", ""))
            status, headers, body = fetch(url, self.token)
        if status in (401, 403):
            raise Broken("the image is not public, or does not exist")
        if status == 404:
            return None
        return parse_json(body, url)

    def _anonymous_token(self, challenge):
        fields = dict(re.findall(r'(\w+)="([^"]*)"', challenge))
        if "realm" not in fields:
            raise Unchecked(f"{self.base}: asks for a login this check does not know")
        query = {"scope": f"repository:{self.repo}:pull"}
        if "service" in fields:
            query["service"] = fields["service"]
        url = f"{fields['realm']}?{urllib.parse.urlencode(query)}"
        status, _, body = fetch(url)
        if status != 200:
            raise Broken(f"the image is not public, or does not exist (HTTP {status} for an anonymous token)")
        answer = parse_json(body, url)
        token = answer.get("token") or answer.get("access_token")
        if not token:
            raise Unchecked(f"{fields['realm']}: no token in the answer")
        return token


def platforms(registry, manifest):
    """Return the (os, architecture) pairs a manifest offers."""
    if "manifests" in manifest:
        entries = [entry.get("platform", {}) for entry in manifest["manifests"]]
    else:  # a single-platform image keeps this in its config blob
        digest = manifest.get("config", {}).get("digest")
        config = registry.get(f"blobs/{digest}") if digest else None
        if config is None:
            raise Unchecked("the image config could not be read")
        entries = [config]
    return {(entry.get("os"), entry.get("architecture")) for entry in entries}


def docker_hub_tag(repo, tag):
    """Return (digest, platforms) of a Docker Hub tag, or (None, None) if there is none.

    Docker Hub allows 100 anonymous manifest reads per hour and address, and GitHub's
    runners share addresses. Its tag API is outside that limit.
    """
    url = f"https://hub.docker.com/v2/repositories/{repo}/tags/{tag}"
    status, _, body = fetch(url)
    if status == 404:
        return None, None
    if status != 200:
        raise Unchecked(f"hub.docker.com: HTTP {status}")
    answer = parse_json(body, url)
    if not answer.get("images"):
        raise Unchecked("hub.docker.com: no platforms in the answer")
    return answer.get("digest"), {(i.get("os"), i.get("architecture")) for i in answer["images"]}


def check_image(image):
    """Raise Broken or Unchecked unless the registry offers the image for linux/amd64."""
    host, repo, tag, digest = split_image(image)
    registry = Registry(host, repo)
    # With a tag and a digest, Docker pulls the digest, but a tag that is gone is stale too.
    for reference in filter(None, (tag or None if digest else tag or "latest", digest)):
        if host == "registry-1.docker.io" and reference != digest:
            tag_digest, found = docker_hub_tag(repo, reference)
        else:
            tag_digest = None
            manifest = registry.get(f"manifests/{reference}")
            found = None if manifest is None else platforms(registry, manifest)
        if found is None:
            raise Broken(f"{reference} does not exist, or is not public")
        if PLATFORM not in found:
            names = ", ".join(sorted(f"{o}/{a}" for o, a in found if o != "unknown"))
            raise Broken(f"{reference} has no linux/amd64 build (it has: {names or 'none'})")
        if digest and tag_digest == digest:
            return  # the tag and the digest are the same image


def check_template(path):
    """Return a list of (level, message). Levels: ok, fail, unchecked, excepted."""
    try:
        text = path.read_bytes()
        if b"<!DOCTYPE" in text or b"<!ENTITY" in text:
            return [("fail", "has a DOCTYPE or an entity, which Unraid templates do not use")]
        root = ET.fromstring(text)
    except (ET.ParseError, UnicodeError, ValueError) as exc:
        return [("fail", f"not valid XML: {exc}")]
    except OSError as exc:
        return [("fail", f"cannot be read: {exc}")]

    # ca_profile.xml describes the maintainer and names no image.
    if root.tag == "Maintainer":
        return [("ok", "maintainer profile, no image")]
    if root.tag != "Container":
        return [("fail", f"root element is <{root.tag}>, expected <Container>")]
    images = [(element.text or "").strip() for element in root.iter("Repository")]
    if len(images) > 1:
        return [("fail", f"{len(images)} <Repository> elements, expected one")]
    image = images[0] if images else ""
    if not image:
        return [("fail", "no image: <Repository> is missing or empty")]
    if not IMAGE.fullmatch(image):
        return [("fail", f"{image!r}: not a valid image name")]

    problems, results = {}, []
    _, _, tag, digest = split_image(image)
    if not tag and not digest:
        problems["tag"] = f"{image}: no tag. Pin a released version."
    elif tag.lower() == "latest":
        problems["tag"] = f"{image}: uses `latest`. Pin a released version."
    try:
        check_image(image)
    except Broken as exc:
        problems["image"] = f"{image}: {exc}"
    except Unchecked as exc:
        results.append(("unchecked", f"{image}: {exc}"))

    for rule, message in problems.items():
        reason = EXCEPTIONS.get((path.name, rule))
        results.append(("excepted", f"{message} Allowed: {reason}") if reason else ("fail", message))
    for name, rule in EXCEPTIONS:
        unknown = rule == "image" and results and results[0][0] == "unchecked"
        if name == path.name and rule not in problems and not unknown:
            results.append(("fail", f"the exception for rule '{rule}' is not needed any more. Remove it."))
    return results or [("ok", image)]


def main(arguments):
    paths = [Path(a) for a in arguments] or sorted((ROOT / "drumsergio").glob("*.xml"))
    if not paths:
        print("FAIL       no templates found")
        return 1
    gone = sorted({name for name, _ in EXCEPTIONS if not (ROOT / "drumsergio" / name).exists()})
    if gone:
        print(f"FAIL       exceptions for templates that do not exist: {', '.join(gone)}. Remove them.")
        return 1
    with ThreadPoolExecutor(max_workers=8) as pool:
        checked = list(zip(paths, pool.map(check_template, paths)))

    labels = {"ok": "OK", "fail": "FAIL", "unchecked": "UNCHECKED", "excepted": "EXCEPTION"}
    count = dict.fromkeys(labels, 0)
    for path, results in checked:
        for level, message in results:
            count[level] += 1
            print(f"{labels[level]:<10} {path.name}: {message}")
    print(
        f"\n{len(paths)} templates: {count['ok']} fine, {count['fail']} problems, "
        f"{count['unchecked']} not checked, {count['excepted']} exceptions"
    )
    if count["unchecked"]:
        print("Not checked means a registry did not answer. It does not mean a tag is missing. Run the check again.")
    if count["fail"]:
        return 1
    return 2 if count["unchecked"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
