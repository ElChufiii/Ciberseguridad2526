#!/bin/bash
set -e

# Activar entorno Python
source /opt/pi-scanner/venv/bin/activate

BASE=/opt/pi-scanner
RESULTS="$BASE/results"

# Limpiar escaneos viejos (mantener últimos 5)
cd "$RESULTS"
ls -t | tail -n +6 | xargs -I {} rm -rf {} 2>/dev/null || true

# Crear carpeta para este escaneo
TIMESTAMP=$(date -u +%Y%m%dT%H%M%SZ)
OUTDIR="$RESULTS/$TIMESTAMP"
mkdir -p "$OUTDIR"

echo "[+] Carpeta de salida: $OUTDIR"

# Detectar IP y subred
IP_INFO=$(ip -4 -o addr show scope global | awk '{print $4; exit}')
if [ -z "$IP_INFO" ]; then
    echo "[ERROR] No se pudo detectar la IP."
    exit 1
fi

NETWORK_BASE=$(echo "$IP_INFO" | cut -d'.' -f1-3)
echo "[+] Subred detectada: $NETWORK_BASE.0/24"

# Dividir en rangos para escaneo
SEGMENTS=("1-63" "64-126" "127-189" "190-254")

# Escanear hosts por segmento
for SEG in "${SEGMENTS[@]}"; do
    START=$(echo $SEG | cut -d'-' -f1)
    END=$(echo $SEG | cut -d'-' -f2)
    RANGE="$NETWORK_BASE.$START-$END"

    echo "[+] Escaneando rango $RANGE..."
    nmap -sS -sV -O --top-ports 1000 --open -oX "$OUTDIR/scan-$START-$END.xml" "$RANGE" || true
    sleep 2
done

# Combinar todos los XML en uno solo para procesar
python3 /opt/pi-scanner/merge_nmap_xml.py "$OUTDIR" "$OUTDIR/scan_combined.xml"

# Parsear XML a JSON
python3 /opt/pi-scanner/parse_to_json.py "$OUTDIR/scan_combined.xml"

# Añadir vulnerabilidades desde NVD
python3 /opt/pi-scanner/map_vulns.py "$OUTDIR/scan_intermediate.json" "$OUTDIR/scan_final.json"

echo "[✔] Escaneo completado. JSON final: $OUTDIR/scan_final.json"

