#!/usr/bin/env python3
"""Fail if music/manifest.json names a file that is missing here or differs from it.

The apps keep a downloaded song only if its size and SHA-256 match the list, so a list
published without its files (as on 11 Dec 2026) makes every download fail. Run from the
repository root: python3 music/check_manifest.py
"""
import hashlib, json, os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
manifest = json.load(open(os.path.join(ROOT, "manifest.json"), encoding="utf-8"))
errors = []
if manifest.get("schema") != 1:
    errors.append("schema must be 1")
seen = set()
for t in manifest.get("tracks", []):
    tid = t.get("id", "")
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,63}", tid) or tid in seen:
        errors.append(f"{tid!r}: bad or duplicate id"); continue
    seen.add(tid)
    if t.get("file") != tid + ".m4a":
        errors.append(f"{tid}: file must be {tid}.m4a"); continue
    path = os.path.join(ROOT, t["file"])
    if not os.path.isfile(path):
        errors.append(f"{tid}: {t['file']} is listed but not in music/"); continue
    data = open(path, "rb").read()
    if len(data) != t.get("bytes"):
        errors.append(f"{tid}: {len(data)} bytes, list says {t.get('bytes')}")
    if hashlib.sha256(data).hexdigest() != t.get("sha256"):
        errors.append(f"{tid}: SHA-256 differs from the list")
for e in errors:
    print("ERROR", e)
print(f"{len(seen)} tracks checked, {len(errors)} problems")
sys.exit(1 if errors else 0)
