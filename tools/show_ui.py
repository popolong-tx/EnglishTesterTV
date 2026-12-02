import sys
import xml.etree.ElementTree as ET

p = sys.argv[1] if len(sys.argv) > 1 else r"D:/workbuddy_space/TOOL/wordlock/tools/ui_lock.xml"
root = ET.parse(p).getroot()
for n in root.iter("node"):
    t = n.get("text") or ""
    rid = n.get("resource-id") or ""
    if t or rid:
        print(repr(t), "|", rid, "|", n.get("bounds"), "|clickable=", n.get("clickable"))
