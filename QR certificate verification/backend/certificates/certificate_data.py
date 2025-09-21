from datetime import date

class CertificateData:
    def __init__(self, name, certificate_id, issued_date, expiry_date, face_image_path):
        self.name = name
        self.certificate_id = certificate_id
        self.issued_date = issued_date
        self.expiry_date = expiry_date
        self.face_image_path = face_image_path

    def is_expired(self, current_date=None):
        current_date = current_date or date.today()
        return current_date > self.expiry_date

    def __repr__(self):
        return (f"CertificateData(name={self.name}, certificate_id={self.certificate_id}, "
                f"issued_date={self.issued_date}, expiry_date={self.expiry_date}, "
                f"face_image_path={self.face_image_path})")
