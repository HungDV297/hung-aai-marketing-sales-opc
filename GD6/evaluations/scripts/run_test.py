import sys, subprocess, os
sys.path.insert(0, '/root/NhanVien/LinhAn/PhongMarketingSales/GD6/evaluations/scripts')
# Import and run
from generate_compliance_report import generate_markdown
result = generate_markdown()
out = '/root/NhanVien/LinhAn/PhongMarketingSales/GD6/evaluations/results/COMPLIANCE_TEST_RESULT.md'
with open(out, 'w') as f:
    f.write(result)
print('=== MARKDOWN GENERATED ===')
print(f'File: {out} ({result.count(chr(10))+1} lines)')
for line in result.split('\n'):
    if '| Agent |' in line or '|-------|' in line:
        print(line)
    elif any(line.startswith(f'| {a}') for a in ['AlexHormozi', 'ThaoTran', 'NguyenPhuoc', 'VyVy', 'NguyenNga']):
        print(line)
print('---')
for line in result.split('\n'):
    if 'Agent pass compliance' in line or 'Không có agent' in line or 'Agent đạt kết quả' in line:
        print(line)
print('=== DONE ===')
