# -*- coding: utf-8 -*-
"""通过 GitHub Blob API 下载 KET/PET 词表 JSON（raw 直连超时，API 可用）。"""
import urllib.request
import json
import base64
import os

BASE = r"D:\workbuddy_space\TOOL\wordlock\data\raw"
REPO = "wutao667/english-vocab-lists"
FILES = [
    ("ket", "KET单词表_A2Key_2025版_1723词.json"),
    ("pet", "PET单词表_B1Preliminary_2025版_3099词.json"),
]


def api_get(path):
    url = "https://api.github.com/repos/%s/%s" % (REPO, path.lstrip("/"))
    req = urllib.request.Request(url, headers={
        "User-Agent": "Mozilla/5.0",
        "Accept": "application/vnd.github+json",
    })
    return json.load(urllib.request.urlopen(req, timeout=60))


os.makedirs(BASE, exist_ok=True)
for stage, name in FILES:
    meta = api_get("contents/%s/%s" % (stage, urllib.parse.quote(name)))
    sha = meta["sha"]
    blob = api_get("git/blobs/%s" % sha)
    raw = base64.b64decode(blob["content"])
    out = os.path.join(BASE, stage + ".json")
    with open(out, "wb") as f:
        f.write(raw)
    data = json.loads(raw.decode("utf-8"))
    print(stage, "sha=", sha[:10], "bytes=", len(raw),
          "items=", len(data) if isinstance(data, list) else list(data.keys()))
