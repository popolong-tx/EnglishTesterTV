# -*- coding: utf-8 -*-
"""通过 GitHub Blob API 下载初中、高中带音标例句词库（jar 内容不进对话上下文）。"""
import os
import json
import base64
import urllib.request

BASE = r"D:\workbuddy_space\TOOL\wordlock\data\raw"
os.makedirs(BASE, exist_ok=True)
API = "https://api.github.com/repos/KyleBing/english-vocabulary/git/blobs/"

BLOBS = {
    "初中": "be41fe813f46f67291c2f1adb3b9b798f3b3ca84",
    "高中": "1859433a3eca0e25f86f1b4997a8d93dc18e2e01",
}

for name, sha in BLOBS.items():
    req = urllib.request.Request(
        API + sha,
        headers={"User-Agent": "Mozilla/5.0", "Accept": "application/vnd.github+json"},
    )
    with urllib.request.urlopen(req, timeout=180) as resp:
        obj = json.load(resp)
    raw = base64.b64decode(obj["content"])
    path = os.path.join(BASE, name + ".jsonl")
    with open(path, "wb") as f:
        f.write(raw)
    lines = raw.decode("utf-8").splitlines()
    print(name, "bytes=", len(raw), "lines=", len(lines))
    print("sample:", lines[0][:220] if lines else "EMPTY")
