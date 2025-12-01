#!/usr/bin/env python3
import sys
import os
import xml.etree.ElementTree as ET

directory = sys.argv[1]
outfile = sys.argv[2]

combined = ET.Element("nmaprun")

for file in sorted(os.listdir(directory)):
    if not file.endswith(".xml") or "combined" in file:
        continue
    tree = ET.parse(os.path.join(directory, file))
    root = tree.getroot()
    for host in root.findall("host"):
        combined.append(host)

ET.ElementTree(combined).write(outfile, encoding="utf-8", xml_declaration=True)
print(f"[OK] XML combinado: {outfile}")
