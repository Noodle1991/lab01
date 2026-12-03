#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
umask 077
mkdir -p audit_reports/{json,text,xlsx,odt}
REPORTS="$PWD/audit_reports"
BENCH_DIR="${BENCH_DIR:-$HOME/docker-bench-security}"
command -v trivy >/dev/null
command -v docker >/dev/null
docker info >/dev/null
python3 -c 'import openpyxl, odf'
printf 'check\tstatus\n' > "$REPORTS/text/audit-status.tsv"

# Нативный запуск официального Docker Bench v1.6.0 на Linux.
if [[ -f "$BENCH_DIR/docker-bench-security.sh" ]]; then
    if (cd "$BENCH_DIR" && sudo bash docker-bench-security.sh -b) 2>&1 | tee "$REPORTS/text/docker-bench-security-cis.txt"; then
        printf 'CIS\tcompleted\n' >> "$REPORTS/text/audit-status.tsv"
    else
        printf 'CIS\tcheck exit status and log\n' >> "$REPORTS/text/audit-status.tsv"
    fi
else
    printf 'CIS\tmissing source\n' >> "$REPORTS/text/audit-status.tsv"
fi

images=(nginx:alpine python:3.11-alpine postgres:16-alpine lab06-app:local)
if docker image inspect docker/docker-bench-security:latest >/dev/null 2>&1; then
    images+=(docker/docker-bench-security:latest)
fi
for img in "${images[@]}"; do
    name="$(printf '%s' "$img" | tr '/:' '--')"
    output="$REPORTS/json/${name}-trivy.json"
    rm -f "$output"
    echo "=== Trivy: $img ==="
    if trivy image --scanners vuln --timeout 10m --format json --output "$output" "$img"; then
        printf '%s\tcompleted\n' "$img" >> "$REPORTS/text/audit-status.tsv"
    else
        rm -f "$output"
        printf '%s\tfailed\n' "$img" >> "$REPORTS/text/audit-status.tsv"
    fi
done
python3 convert_reports.py
tree "$REPORTS"
cat "$REPORTS/text/audit-status.tsv"
