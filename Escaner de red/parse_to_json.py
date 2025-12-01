#!/usr/bin/env python3
import json
import xml.etree.ElementTree as ET
import sys

INPUT = sys.argv[1]
OUTPUT = "/opt/pi-scanner/scan_intermediate.json"

tree = ET.parse(INPUT)
root = tree.getroot()

hosts = []

for host in root.findall("host"):
    addr = host.find("address")
    if addr is None:
        continue

    ip = addr.get("addr")

    ports_list = []
    ports = host.find("ports")
    if ports:
        for p in ports.findall("port"):
            if p.find("state").get("state") != "open":
                continue

            service = p.find("service")
            ports_list.append({
                "port": p.get("portid"),
                "protocol": p.get("protocol"),
                "service": service.get("name") if service is not None else "",
                "version": service.get("version") if service is not None else ""
            })

    hosts.append({
        "ip": ip,
        "ports": ports_list
    })

with open(OUTPUT, "w") as f:
    json.dump({"hosts": hosts}, f, indent=2)

print(f"[OK] Guardado: {OUTPUT}")
