#!/usr/bin/env python3
import json, sys, base64, urllib.request, urllib.error, pathlib
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
API="https://api.github.com"; OWNER="Muddasir0994"; REPO="toolnest"
ROOT=pathlib.Path.home()/"workspace/toolnest"
def api(method, path, data=None):
    body=json.dumps(data).encode() if data is not None else None
    req=urllib.request.Request(API+path, data=body, method=method)
    req.add_header("Accept","application/vnd.github+json"); req.add_header("X-GitHub-Api-Version","2022-11-28")
    if body: req.add_header("Content-Type","application/json")
    add_surrogate_to_request(req,"custom.github",allowed_hosts=["api.github.com"])
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            raw=r.read().decode(); return r.status, json.loads(raw) if raw else None
    except urllib.error.HTTPError as e:
        try: detail=json.load(e)
        except Exception: detail=e.read().decode()[:300]
        return e.code, {"error":detail}
s,out=api("GET",f"/repos/{OWNER}/{REPO}")
print("repo check:",s, out.get("full_name") if isinstance(out,dict) else out)
if s==404:
    s,out=api("POST","/user/repos",{"name":REPO,"private":False,"description":"ToolNest - free online tools"})
    print("create repo:",s, out.get("full_name") if isinstance(out,dict) else out)
    if s!=201: sys.exit(1)
files=sorted(p.name for p in ROOT.glob("*.html"))+["assets/style.css","assets/app.js","assets/config.js","assets/layers.js","assets/advanced.js","assets/spec.js","tools.config.json","README.md","sitemap.xml","robots.txt","render.yaml","logo.svg","build.py","deploy_push.py",".nojekyll"]
for name in files:
    content=(ROOT/name).read_bytes()
    payload={"message":f"ToolNest: {name}","content":base64.b64encode(content).decode()}
    s0,cur=api("GET",f"/repos/{OWNER}/{REPO}/contents/{name}")
    if s0==200 and isinstance(cur,dict) and cur.get("sha"): payload["sha"]=cur["sha"]
    s,out=api("PUT",f"/repos/{OWNER}/{REPO}/contents/{name}",payload)
    print("upload",name,s)
