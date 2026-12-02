# -*- coding: utf-8 -*-
"""从 英语词汇整理.md 解析 145 条词条 -> mywords.json"""
import re, json, os

MD = r"D:\workbuddy_space\TOOL\英语词汇整理.md"
OUT = r"D:\workbuddy_space\TOOL\wordlock\data\mywords.json"

with open(MD, encoding="utf-8") as f:
    lines = f.read().splitlines()

rows = []
for line in lines:
    s = line.strip()
    if not s.startswith("|"):
        continue
    parts = [p.strip() for p in s.strip("|").split("|")]
    if len(parts) < 4:
        continue
    if not re.fullmatch(r"\d+", parts[0]):
        continue
    num = int(parts[0])
    word, meaning, note = parts[1], parts[2], parts[3]
    # strip markdown markers
    note = note.replace("**", "").replace("↺", "").replace("⚠", "").strip()
    rows.append({"no": num, "word": word, "meaning": meaning, "note": note})

rows.sort(key=lambda r: r["no"])

out = {
    "name": "我的手写笔记词库",
    "version": 1,
    "source": "13 张手写笔记照片，2026-11-29 录入",
    "words": rows,
}
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)

print("parsed", len(rows), "words ->", OUT)
print("first:", rows[0])
print("last:", rows[-1])
