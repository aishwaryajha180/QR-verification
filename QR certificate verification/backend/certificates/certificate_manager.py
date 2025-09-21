from .certificate_data import CertificateData
from datetime import date

class CertificateManager:
    def create_certificate(self, name, face_image_path, issued_date, expiry_date):
        # Generate unique certificate ID from name and dates (simple hash)
        cert_id = "CERT" + str(abs(hash(f"{name}{issued_date}{expiry_date}")))
        return CertificateData(name, cert_id, issued_date, expiry_date, face_image_path)

    def validate_certificate(self, certificate_data):
        # Validate if certificate is not expired
        return not certificate_data.is_expired()

    def certificate_status(self, certificate_data):
        if certificate_data.is_expired():
            return "Expired"
        else:
            # Other validation logic can go here
            return "Valid"
