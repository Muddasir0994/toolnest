#!/usr/bin/env python3
"""Deploy ToolNest in ONE commit via Git Data API (one Pages build)."""
import json, sys, pathlib, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
API = "https://api.github.com"; OWNER = "Muddasir0994"; REPO = "toolnest"
ROOT = pathlib.Path.home() / "workspace/toolnest"

def api(method, path, data=None):
    body = json.dumps(data).encode() if data is not None else None
    req = urllib.request.Request(API + path, data=body, method=method)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    if body: req.add_header("Content-Type", "application/json")
    add_surrogate_to_request(req, "custom.github", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            raw = r.read().decode(); return r.status, json.loads(raw) if raw else None
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()[:500]

files = sorted(p.name for p in ROOT.glob("*.html")) + [
    "assets/style.css", "assets/app.js", "assets/config.js", "assets/layers.js",
    "assets/advanced.js", "assets/spec.js", "tools.config.json", "README.md",
    "sitemap.xml", "robots.txt", "render.yaml", "logo.svg", "build.py",
    "deploy_push.py", "deploy_single.py", ".nojekyll", "manifest.webmanifest", "sw.js"]

s, ref = api("GET", f"/repos/{OWNER}/{REPO}/git/ref/heads/main")
print("ref", s)
head_sha = ref["object"]["sha"]
s, commit = api("GET", f"/repos/{OWNER}/{REPO}/git/commits/{head_sha}")
base_tree = commit["tree"]["sha"]
print("head", head_sha[:8], "tree", base_tree[:8])

tree = []
for name in files:
    content = (ROOT / name).read_text(errors="surrogateescape")
    tree.append({"path": name, "mode": "100644", "type": "blob", "content": content})
s, new_tree = api("POST", f"/repos/{OWNER}/{REPO}/git/trees",
                  {"base_tree": base_tree, "tree": tree})
print("tree", s, new_tree.get("sha", "")[:8] if isinstance(new_tree, dict) else new_tree)
if s not in (200, 201): sys.exit(1)
s, new_commit = api("POST", f"/repos/{OWNER}/{REPO}/git/commits", {
    "message": "ToolNest: navbar header footer categories proper, Timer aur Counter tools, kul 59",
    "tree": new_tree["sha"], "parents": [head_sha]})
print("commit", s, new_commit.get("sha", "")[:8] if isinstance(new_commit, dict) else new_commit)
if s not in (200, 201): sys.exit(1)
s, out = api("PATCH", f"/repos/{OWNER}/{REPO}/git/refs/heads/main",
             {"sha": new_commit["sha"]})
print("update ref", s)
