class RevocationList:
    def __init__(self):
        self.revoked_certs = set()

    def revoke(self, cert_id):
        self.revoked_certs.add(cert_id)

    def is_revoked(self, cert_id):
        return cert_id in self.revoked_certs
    
    def unrevoke(self, cert_id):
        self.revoked_certs.discard(cert_id)
