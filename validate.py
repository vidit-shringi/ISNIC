"""Offline checks for proposed public CNAME records. Does not modify DNS."""
import json
import re
import sys
from pathlib import Path

RESERVED = set("admin www api mail login support internshield isnic ims auth accounts security".split())
HOSTS = {"pages.dev", "github.io", "vercel.app", "netlify.app"}

def label(value):
    return re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?", value)

def check(name, data):
    if not label(name) or len(name)>40 or name.startswith("xn--") or name in RESERVED:
        raise ValueError("invalid or reserved name")
    if not isinstance(data,dict) or set(data) != {"owner","target"}:
        raise ValueError("supply only owner and target")
    owner, target = data["owner"], data["target"]
    if not isinstance(owner,str) or len(owner)>39 or not label(owner) or "--" in owner:
        raise ValueError("invalid lowercase GitHub username")
    if not isinstance(target,str) or len(target)>253:
        raise ValueError("invalid hostname")
    parts = target.split(".")
    if len(parts)<3 or not all(map(label,parts)) or ".".join(parts[-2:]) not in HOSTS:
        raise ValueError("expected a supported project hostname")

def validate(path):
    if path.is_symlink() or not path.is_file() or path.suffix != ".json" or path.stat().st_size>1024:
        raise ValueError("expected a small JSON file")
    check(path.stem,json.loads(path.read_text(encoding="utf8")))

if __name__=="__main__":
    for path in Path("domains").iterdir():
        if path.name==".gitkeep":
            continue
        try:
            validate(path)
        except (ValueError,OSError) as exc:
            sys.exit(f"{path.name!r}: {exc}")
    print("Request format checks passed. Ownership and availability need manual review.")
