import json
from pathlib import Path
from collections import Counter
from openpyxl import Workbook
from odf.opendocument import OpenDocumentText
from odf.text import P, H

root = Path(__file__).resolve().parent / "audit_reports"
for folder in ("xlsx", "odt"):
    (root / folder).mkdir(parents=True, exist_ok=True)

for path in sorted((root / "json").glob("*.json")):
    try:
        data = json.loads(path.read_text())
    except (OSError, ValueError) as exc:
        print(f"Skipped {path.name}: {exc}")
        continue
    book = Workbook()
    sheet = book.active
    sheet.title = "Vulnerabilities"
    sheet.append(["Target", "Class", "Package", "CVE", "Severity", "Installed", "Fixed", "Status", "Layer", "Title"])
    doc = OpenDocumentText()
    doc.text.addElement(H(outlinelevel=1, text=path.stem))
    counts = Counter()
    for result in data.get("Results") or []:
        for item in result.get("Vulnerabilities") or []:
            layer = item.get("Layer") or {}
            row = [result.get("Target", ""), result.get("Class", ""), item.get("PkgName", ""), item.get("VulnerabilityID", ""), item.get("Severity", "UNKNOWN"), item.get("InstalledVersion", ""), item.get("FixedVersion", ""), item.get("Status", ""), layer.get("DiffID") or layer.get("Digest") or "", item.get("Title", "")]
            # Trivy metadata is external input: do not let spreadsheet cells execute formulas.
            sheet.append(["'" + v if isinstance(v, str) and v.startswith(("=", "+", "-", "@")) else v for v in row])
            counts[row[4]] += 1
            doc.text.addElement(P(text=f"{row[3]} | {row[4]} | {row[2]} | installed: {row[5]} | fixed: {row[6] or 'not reported'}"))
    sheet.freeze_panes = "A2"
    sheet.auto_filter.ref = sheet.dimensions
    for col, width in zip("ABCDEFGHIJ", [38, 17, 26, 22, 14, 20, 20, 18, 30, 60]):
        sheet.column_dimensions[col].width = width
    summary = book.create_sheet("Summary")
    summary.append(["Severity", "Findings"])
    for level in ("CRITICAL", "HIGH", "MEDIUM", "LOW", "UNKNOWN"):
        summary.append([level, counts[level]])
    doc.text.addElement(P(text="Findings: " + str(dict(counts))))
    book.save(root / "xlsx" / (path.stem + ".xlsx"))
    doc.save(str(root / "odt" / (path.stem + ".odt")))
    print(path.name, dict(counts))
