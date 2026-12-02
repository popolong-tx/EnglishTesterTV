# -*- coding: utf-8 -*-
import json, os
RAW = r"D:\workbuddy_space\TOOL\wordlock\data\raw"

def load(name):
    out=[]
    with open(os.path.join(RAW,name+".jsonl"),encoding="utf-8") as f:
        for line in f:
            line=line.strip()
            if line:
                try: out.append(json.loads(line))
                except Exception: pass
    return out

j=load("初中"); s=load("高中")
jw={x.get("word","").strip().lower() for x in j if x.get("word","").strip()}
sw={x.get("word","").strip().lower() for x in s if x.get("word","").strip()}
print("junior lines",len(j),"unique",len(jw),"with trans",sum(1 for x in j if x.get("translations")))
print("senior lines",len(s),"unique",len(sw),"with trans",sum(1 for x in s if x.get("translations")))
print("overlap",len(jw&sw),"union",len(jw|sw))
for x in s[:3]: print("senior sample keys",list(x.keys()),"word",x.get("word"),"trans",x.get("translations"))
