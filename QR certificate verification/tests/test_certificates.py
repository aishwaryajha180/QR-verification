import pytest
from backend.certificates.certificate_data import CertificateData
from backend.certificates.certificate_manager import CertificateManager
from datetime import date, timedelta

def test_certificate_expiry():
    issue_date = date.today() - timedelta(days=10)
    expiry_date = date.today() + timedelta(days=10)
    cert = CertificateData("Test User", "CERT123", issue_date, expiry_date, "face.jpg")
    assert not cert.is_expired()

    expired_cert = CertificateData("Expired User", "CERT999", issue_date - timedelta(days=30), issue_date - timedelta(days=1), "face.jpg")
    assert expired_cert.is_expired()

def test_certificate_manager_create_validate():
    manager = CertificateManager()
    issue_date = date.today()
    expiry_date = date.today() + timedelta(days=30)
    cert = manager.create_certificate("Test User", "face.jpg", issue_date, expiry_date)
    assert cert.name == "Test User"
    assert not manager.validate_certificate(cert)
    status = manager.certificate_status(cert)
    assert status == "Valid"
