"""Execute compliance test generator."""
if __name__ == '__main__':
    import sys, os
    sys.path.insert(0, '/root/NhanVien/LinhAn/PhongMarketingSales/GD6/evaluations/scripts')
    # Import and call
    import importlib.util
    spec = importlib.util.spec_from_file_location("gen", "/root/NhanVien/LinhAn/PhongMarketingSales/GD6/evaluations/scripts/generate_compliance_report.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
