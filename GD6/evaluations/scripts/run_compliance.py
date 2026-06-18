#!/usr/bin/env python3
"""Runner for compliance test."""
import sys
sys.path.insert(0, '/root/NhanVien/LinhAn/PhongMarketingSales/GD6/evaluations/scripts')
import importlib.util
spec = importlib.util.spec_from_file_location("compliance_test", "/root/NhanVien/LinhAn/PhongMarketingSales/GD6/evaluations/scripts/compliance_test.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
mod.main()
