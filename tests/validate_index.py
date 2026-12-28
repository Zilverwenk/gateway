"""Offline structural checks for Zilverwenk gateway; no network, writes or authorization effects."""
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
idx = json.loads((ROOT / "index.json").read_text(encoding="utf-8"))
schema = json.loads((ROOT / "index.schema.json").read_text(encoding="utf-8"))

def require(ok, label):
    if not ok:
        raise ValueError(label)

require(set(idx) == set(schema["required"]), "INDEX_FIELDS")
require(idx["gateway_version"] == "0.1.0", "VERSION")
require(idx["scope"] == "public-only", "SCOPE")
require(idx["operational_authority_granted"] is False, "AUTHORITY")
require(set(idx["languages"]) == {"nl", "en"}, "LANGUAGES")
repo = idx["source"]["repository"]
commit = idx["source"]["commit_sha"]
require(repo == "derkkraai66/field-codex-3.0", "SOURCE_REPO")
require(re.fullmatch(r"[a-f0-9]{40}", commit) is not None, "PINNED_COMMIT")
require(idx["source"]["register_snapshot_date"] <= idx["updated_on"], "SOURCE_DATE")
require(set(idx["entrypoints"]) == set(schema["properties"]["entrypoints"]["required"]), "ENTRYPOINT_FIELDS")
for key, path in idx["entrypoints"].items():
    target = ROOT / path
    require(target.resolve().is_relative_to(ROOT.resolve()), "ENTRYPOINT_SCOPE:" + key)
    require(target.is_file(), "ENTRYPOINT_EXISTS:" + path)
ids = set()
for resource in idx["resources"]:
    ident, path = resource["id"], resource["path"]
    require(ident not in ids, "DUPLICATE_ID:" + ident)
    ids.add(ident)
    require(not path.startswith("/") and ".." not in Path(path).parts, "SOURCE_PATH:" + ident)
    require(re.fullmatch(r"[a-f0-9]{40}", resource["blob_sha"]) is not None, "BLOB_SHA:" + ident)
    pin = urlsplit(resource["pinned_url"])
    live = urlsplit(resource["current_url"])
    raw = urlsplit(resource["raw_url"])
    require((pin.scheme, pin.netloc, pin.path, pin.query) ==
            ("https", "github.com", f"/{repo}/blob/{commit}/{path}", ""), "PIN_URL:" + ident)
    require((live.scheme, live.netloc, live.path, live.query) ==
            ("https", "github.com", f"/{repo}/blob/main/{path}", ""), "LIVE_URL:" + ident)
    require((raw.scheme, raw.netloc, raw.path, raw.query, raw.fragment) ==
            ("https", "raw.githubusercontent.com", f"/{repo}/{commit}/{path}", "", ""), "RAW_URL:" + ident)
    require(pin.fragment == live.fragment, "FRAGMENT:" + ident)
require("public-register" in ids, "REGISTER")
print(f"PASS: {len(ids)} unique pinned public source routes; {len(idx['entrypoints'])} local entrypoints; no authority granted.")
print("Offline structure only; not a network reachability or participant behavior test.")
