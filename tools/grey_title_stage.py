#!/usr/bin/env python3
"""Validate or stage the two previously approved owner-local title archives.
No ROM extraction, engine changes, external downloads, music, or build execution.
"""
from pathlib import Path
import argparse
import hashlib
import json
import os
import shutil
import tempfile
import struct

ARCHIVES = [
  {
    "path": "a/0/2/6",
    "clean_sha": "e672f5dd24c14d0d196c4281e0749bde82792a295e03bde927271c821d89b535",
    "target_sha": "8e860e1a3743665de68129b2e87384c9773cd02e1be7960b9b9357b36e2bfc09",
    "clean_len": 23860,
    "target_len": 21308,
    "count": 15,
    "changed": [
      0,
      1,
      2
    ]
  },
  {
    "path": "a/1/5/8",
    "clean_sha": "57fc247ef666e45c07cd3978048dcfa3f963b3298eadde7f1ea8632454c57df1",
    "target_sha": "b48f93067f2d89fe4fec6be0f92c1e7d932db1983413e5f9d87776b5dd14d3e9",
    "clean_len": 22716352,
    "target_len": 22642760,
    "count": 479,
    "changed": [
      454,
      455,
      457,
      459,
      461
    ]
  }
]

def sha256(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def validated_source(root, spec):
    path = root / spec["path"]
    if not path.is_file() or path.stat().st_size != spec["target_len"] or sha256(path) != spec["target_sha"]:
        raise ValueError(f"not the approved owner title archive: {spec['path']}")
    with path.open("rb") as f:
        head = f.read(28)
    if head[:4] != b"NARC" or head[16:20] != b"BTAF" or struct.unpack_from("<I", head, 24)[0] != spec["count"]:
        raise ValueError(f"title archive member count mismatch: {spec['path']}")
    return path

def checked_destination(root, spec):
    path = root / spec["path"]
    if not path.is_file():
        raise ValueError(f"destination must already contain its legitimate extracted stock ROMFS: {spec['path']}")
    actual = sha256(path)
    if actual not in (spec["clean_sha"], spec["target_sha"]):
        raise ValueError(f"destination has different title content; manual review required: {spec['path']}")
    return path, actual == spec["target_sha"]

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source-romfs", required=True, type=Path)
    p.add_argument("--destination-romfs", type=Path)
    p.add_argument("--apply", action="store_true", help="Locally replace only two verified stock title archives")
    args = p.parse_args()
    if args.apply and args.destination_romfs is None:
        p.error("--apply requires --destination-romfs")
    source_root = args.source_romfs.resolve()
    sources = [validated_source(source_root, spec) for spec in ARCHIVES]
    result = {"approved_title_archives_verified": len(sources), "native_playback_verified": False, "edited": 0}
    if args.destination_romfs:
        dest_root = args.destination_romfs.resolve()
        if any((p / ".git").exists() for p in (dest_root, *dest_root.parents)):
            p.error("destination must be an extracted local staging directory outside any Git checkout")
        destinations = [checked_destination(dest_root, spec) for spec in ARCHIVES]
        result["destination_compatible"] = True
        if args.apply:
            temp_files = []
            try:
                for source, (dest, same), spec in zip(sources, destinations, ARCHIVES):
                    if same:
                        continue
                    with tempfile.NamedTemporaryFile(dir=dest.parent, prefix=".grey-title-", delete=False) as t:
                        temp = Path(t.name)
                    temp_files.append((temp, dest, spec))
                    shutil.copyfile(source, temp)
                    if sha256(temp) != spec["target_sha"]:
                        raise ValueError("local temporary copy failed verification")
                for temp, dest, spec in temp_files:
                    os.replace(temp, dest)
                    if sha256(dest) != spec["target_sha"]:
                        raise ValueError("local title copy failed verification")
                    result["edited"] += 1
            finally:
                for temp, _, _ in temp_files:
                    temp.unlink(missing_ok=True)
    print(json.dumps(result, indent=2))
if __name__ == "__main__":
    main()
