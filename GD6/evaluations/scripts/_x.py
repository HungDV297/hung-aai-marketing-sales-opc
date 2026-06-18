import sys, os, importlib.util
sys.path.insert(0, '/root/NhanVien/LinhAn/PhongMarketingSales/GD6/evaluations/scripts')

# Import the module
spec = importlib.util.spec_from_file_location(
    "compliance_report",
    "/root/NhanVien/LinhAn/PhongMarketingSales/GD6/evaluations/scripts/generate_compliance_report.py"
)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

# The script should have already run and created the file
# Let's read the result
out = '/root/NhanVien/LinhAn/PhongMarketingSales/GD6/evaluations/results/COMPLIANCE_TEST_RESULT.md'
if os.path.exists(out):
    with open(out) as f:
        content = f.read()
    print("=== MARKDOWN GENERATED ===")
    print(f"File: {out}")
    for line in content.split('\n'):
        if line.startswith('| Agent |') or line.startswith('|-------'):
            print(line)
        elif any(line.startswith(f'| {a}') for a in ['AlexHormozi', 'ThaoTran', 'NguyenPhuoc', 'VyVy', 'NguyenNga']):
            print(line)
    print('---')
    for line in content.split('\n'):
        if 'Agent pass compliance' in line or 'Không có agent' in line or 'Agent đạt kết quả' in line:
            print(line)
    print('=== DONE ===')
else:
    print(f"File {out} not found!")
