# -*- coding: utf-8 -*-
"""把完整词库内嵌进 index.html，并生成 StudyOnTV 兼容题库 JSON。"""
import json
import os
import random
import re

BASE = r"D:\workbuddy_space\TOOL\wordlock"
HTML = os.path.join(BASE, "index.html")
FULL = os.path.join(BASE, "data", "full-bank.json")
OUT_BANK = os.path.join(BASE, "data", "studyontv-bank.json")

with open(FULL, encoding="utf-8") as f:
    words = json.load(f)["words"]

data_js = json.dumps({"words": words}, ensure_ascii=False, separators=(",", ":"))
with open(HTML, encoding="utf-8") as f:
    html = f.read()

new_line = "var BUILTIN = " + data_js + ";"
if "var BUILTIN =" in html:
    html, n = re.subn(r"var BUILTIN = .*?;\n", new_line + "\n", html, count=1, flags=re.S)
    if n != 1:
        raise SystemExit("failed to replace BUILTIN")
else:
    raise SystemExit("BUILTIN not found in index.html")
with open(HTML, "w", encoding="utf-8") as f:
    f.write(html)
print("embedded", len(words), "words into index.html")

# ---- StudyOnTV 题库：干扰项优先同阶段，避免跨级别歧义 ----
random.seed(7)
by_stage = {}
for w in words:
    by_stage.setdefault(w["stage"], []).append(w["meaning"])

items = []
for i, w in enumerate(words, 1):
    correct = w["meaning"]
    pool = [m for m in by_stage.get(w["stage"], []) if m != correct]
    if len(pool) < 3:
        pool = [m for m in {x["meaning"] for x in words} if m != correct]
    opts = random.sample(pool, min(3, len(pool))) + [correct]
    random.shuffle(opts)
    lines = []
    if w["phonetic"]:
        lines.append("音标 /" + w["phonetic"] + "/")
    for ex in w["examples"][:1]:
        lines.append("例句：" + ex["en"] + " — " + ex["cn"])
    if w["note"]:
        lines.append("笔记提示：" + w["note"])
    tip = " | ".join(lines) if lines else "词库来源：" + w["stage"]
    items.append({
        "type": "single",
        "q": "「" + w["word"] + "」的意思是？",
        "a": opts,
        "k": opts.index(correct),
        "difficulty": {"我的笔记": 3, "KET A2": 1, "PET B1": 2, "FCE B2": 3, "初中": 1, "高中": 2}.get(w["stage"], 2),
        "tip": tip,
        "subject": "英语",
        "level": w["stage"],
        "bank": "单词锁词库",
        "id": "wl-%05d" % i,
        "language": "en-US",
    })

bank = {"name": "单词锁词库（笔记 + KET + PET + FCE + 初中 + 高中）", "version": 4, "items": items}
with open(OUT_BANK, "w", encoding="utf-8") as f:
    json.dump(bank, f, ensure_ascii=False, indent=1)
print("studyontv bank:", len(items), "questions ->", OUT_BANK)
