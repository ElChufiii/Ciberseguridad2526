#!/usr/bin/env python3
import json
import sys
import uuid
from datetime import datetime

SCAN_INTERMEDIATE = "/opt/pi-scanner/scan_intermediate.json"
VULN_DB = "/opt/pi-scanner/vuln_db.json"
SCAN_FINAL = "/opt/pi-scanner/scan_final.json"
TOP_VULNS = 150


def load_json(path):
    try:
        with open(path, "r") as f:
            return json.load(f)
    except Exception as e:
        print(f"[ERROR] No se pudo cargar {path}: {e}")
        return None


def assign_vulns(service_name, vuln_db):
    """
    Devuelve vulnerabilidades relacionadas con un servicio.
    La búsqueda se basa en coincidencia del nombre del servicio dentro de la descripción.
    """
    vulns = []
    for cve_id, v in vuln_db.items():
        if service_name.lower() in v.get("description", "").lower():
            vulns.append({
                "cve": cve_id,
                "cvss": v.get("cvss", 0),
                "severity": v.get("severity", "UNKNOWN"),
                "description": v.get("description", ""),
                "published": v.get("published", ""),
                "updated": v.get("updated", "")
            })
    return vulns


if __name__ == "__main__":
    scan_data = load_json(SCAN_INTERMEDIATE)
    vuln_db = load_json(VULN_DB)
    if scan_data is None or vuln_db is None:
        sys.exit(1)

    hosts_output = []

    for host in scan_data.get("hosts", []):
        host_entry = {
            "ip": host.get("ip", ""),
            "hostname": host.get("hostname", ""),
            "services": []
        }

        for port in host.get("ports", []):
            service_name = port.get("service", "")
            vulnerabilities = assign_vulns(service_name, vuln_db)

            service_entry = {
                "port": port.get("port", 0),
                "service": service_name,
                "state": port.get("state", "unknown"),
                "vulnerabilities": vulnerabilities
            }

            host_entry["services"].append(service_entry)

        hosts_output.append(host_entry)

    # ➜ Construcción del JSON final EXACTAMENTE con tu formato
    output = {
        "scan_id": f"scan-{uuid.uuid4()}",
        "generated_at": datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ"),
        "hosts": hosts_output
    }

    with open(SCAN_FINAL, "w") as f:
        json.dump(output, f, indent=2)

    print(f"[OK] JSON final generado: {SCAN_FINAL}")

