import pytest
from backend.qr.qr_generator import generate_qr
from backend.qr.qr_scanner import scan_qr
import os

def test_generate_and_scan(tmp_path):
    test_file = tmp_path / "testqr.png"
    data = "CERT123|Test User|2025-09-01|2026-09-01"
    filename = generate_qr(data, str(test_file))
    assert os.path.exists(filename)

    scanned_data = scan_qr(str(test_file))
    assert scanned_data == data
