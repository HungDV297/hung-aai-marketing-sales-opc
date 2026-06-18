#!/usr/bin/env python3
import sys
sys.path.insert(0, '/root/NhanVien/LinhAn/PhongMarketingSales/GD6/evaluations/scripts')
from generate_compliance_report import generate_markdown
md = generate_markdown()
output_path = "/root/NhanVien/LinhAn/PhongMarketingSales/GD6/evaluations/results/COMPLIANCE_TEST_RESULT.md"
with open(output_path, "w") as f:
    f.write(md)
print("=== Markdown generated successfully ===")
print(f"Total lines: {md.count(chr(10))}")
print(f"File written to: {output_path}")
# Print summary
for line in md.split("\n"):
    if line.startswith("| Agent ") and "1" in line:
        print(line)
    elif line.startswith("|-------"):
        print(line)
    elif line.startswith("| Alex") or line.startswith("| Thao") or line.startswith("| NguyenPhuoc") or line.startswith("| VyVy") or line.startswith("| NguyenNga"):
        print(line)
    elif "### Agent pass" in line or "Không có agent" in line or "### Agent đạt" in line:
        print(line)
print("=== DONE ===")
