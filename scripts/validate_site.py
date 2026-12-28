#!/usr/bin/env python3
"""Verify the exact static Interlude design wiki publication boundary."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import sys

SCHEMA = 1
MANIFEST = "publication.json"
ROOT_FILES = {"index.html", "app.js", "styles.css", "data.js", "version.txt", ".nojekyll"}
DATA_KEYS = {
    "tattoos", "sourceStats", "gear", "classes", "skills", "policy",
    "performanceCast", "elfReview", "passiveConversions", "counts", "decision",
    "icons", "buildVersion",
}
ICON_TYPES = {"skills", "gear", "dyes"}
MAX_FILES = 10_000
MAX_FILE_BYTES = 64 * 1024 * 1024
MAX_TOTAL_BYTES = 128 * 1024 * 1024
HEX64 = re.compile(r"[0-9a-f]{64}\Z")
VERSION = re.compile(r"[0-9a-f]{12}\Z")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def icon_file(kind, name):
    require(kind in ICON_TYPES and isinstance(name, str), "Invalid icon identity")
    pattern = r"[0-9]{1,12}" if kind != "dyes" else r"[a-z0-9_]{1,100}"
    require(re.fullmatch(pattern, name) is not None, "Invalid icon filename")
    return f"icons/{kind}/{name}.png"


def read_json(text):
    def no_constant(value):
        raise ValueError("Unexpected nonfinite JSON number")
    def unique(pairs):
        result = {}
        for key, value in pairs:
            require(key not in result, "Duplicate JSON property")
            result[key] = value
        return result
    return json.loads(text, parse_constant=no_constant, object_pairs_hook=unique)


def hash_file(path):
    with path.open("rb") as stream:
        digest = hashlib.sha256()
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
        return digest.hexdigest()


def inventory(root, with_manifest):
    root = Path(root).absolute()
    require(root.is_dir() and not root.is_symlink(), "Site is not a real directory")
    files, size = {}, 0
    allowed_dirs = {"icons", *(f"icons/{kind}" for kind in ICON_TYPES)}
    for directory, dirs, names in os.walk(root, followlinks=False):
        parent = Path(directory)
        for dirname in dirs:
            path = parent / dirname
            require(not path.is_symlink() and path.relative_to(root).as_posix() in allowed_dirs,
                    "Unexpected directory or symlink in static site")
        for name in names:
            path = parent / name
            relative = path.relative_to(root).as_posix()
            info = path.lstat()
            require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1,
                    "Nonregular or linked file in static site")
            require(info.st_size <= MAX_FILE_BYTES, "Site file exceeds size bound")
            require(relative in ROOT_FILES or (with_manifest and relative == MANIFEST)
                    or re.fullmatch(r"icons/(?:skills|gear)/[0-9]{1,12}\.png", relative)
                    or re.fullmatch(r"icons/dyes/[a-z0-9_]{1,100}\.png", relative),
                    "Unexpected path in static site")
            size += info.st_size
            require(size <= MAX_TOTAL_BYTES and len(files) < MAX_FILES,
                    "Static site exceeds inventory bounds")
            files[relative] = {"bytes": info.st_size, "sha256": hash_file(path)}
    expected = ROOT_FILES | ({MANIFEST} if with_manifest else set())
    require(expected <= files.keys(), "Static site lacks required files")
    require(files[".nojekyll"]["bytes"] == 0, "Unexpected .nojekyll contents")
    return files


def validate_payload(root, files):
    version = (root / "version.txt").read_text(encoding="utf-8").strip()
    require(VERSION.fullmatch(version), "Invalid site version")
    body = (root / "data.js").read_text(encoding="utf-8")
    require(body.startswith("window.DESIGN = ") and body.endswith(";\n"),
            "Unexpected data.js wrapper")
    payload = read_json(body[len("window.DESIGN = "):-2])
    require(isinstance(payload, dict) and set(payload) == DATA_KEYS,
            "Public data payload keys changed; review the publication boundary first")
    require(payload["buildVersion"] == version, "Version and public payload disagree")
    icons = payload["icons"]
    require(isinstance(icons, dict) and set(icons) == ICON_TYPES, "Invalid icon categories")
    expected = set()
    for kind, values in icons.items():
        require(isinstance(values, list) and len(values) > 0, "Invalid or empty icon list")
        for value in values:
            relative = icon_file(kind, value)
            require(relative not in expected, "Duplicate icon identity")
            expected.add(relative)
    actual = {name for name in files if name.startswith("icons/")}
    require(expected == actual, "Icon payload and published PNG inventory disagree")
    for name in expected:
        with (root / name).open("rb") as stream:
            require(stream.read(8) == b"\x89PNG\r\n\x1a\n", "Icon does not have a PNG signature")
    html = (root / "index.html").read_text(encoding="utf-8")
    for asset in ("styles.css", "data.js", "app.js"):
        require(f"{asset}?v={version}" in html, "HTML references a different build version")
    return version


def create_manifest(root, input_digest):
    require(isinstance(input_digest, str) and HEX64.fullmatch(input_digest),
            "Invalid opaque publication input digest")
    root = Path(root)
    files = inventory(root, with_manifest=False)
    version = validate_payload(root, files)
    value = {"schemaVersion": SCHEMA, "inputDigest": input_digest,
             "buildVersion": version, "files": files}
    with (root / MANIFEST).open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(value, stream, indent=2, sort_keys=True)
        stream.write("\n")
    return verify_site(root)


def verify_site(root):
    root = Path(root)
    files = inventory(root, with_manifest=True)
    version = validate_payload(root, files)
    value = read_json((root / MANIFEST).read_text(encoding="utf-8"))
    require(isinstance(value, dict) and set(value) ==
            {"schemaVersion", "inputDigest", "buildVersion", "files"},
            "Invalid publication manifest schema")
    require(type(value["schemaVersion"]) is int and value["schemaVersion"] == SCHEMA,
            "Unsupported publication schema")
    require(isinstance(value["inputDigest"], str) and HEX64.fullmatch(value["inputDigest"]),
            "Invalid publication input digest")
    require(value["buildVersion"] == version, "Manifest and site versions disagree")
    del files[MANIFEST]
    require(value["files"] == files, "Publication file hashes or paths disagree")
    return value


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", type=Path)
    args = parser.parse_args(argv)
    try:
        result = verify_site(args.site)
    except (OSError, ValueError, TypeError, KeyError):
        # Avoid echoing private payload text or untrusted path/value strings.
        print("Static wiki publication verification failed.", file=sys.stderr)
        return 1
    print(f"Verified static wiki {result['buildVersion']}: {len(result['files'])} generated files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
