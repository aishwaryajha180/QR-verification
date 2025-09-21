import pytest
from backend.security.digital_signature import DigitalSignature
from backend.security.encryption import SimpleEncryptor
from backend.security.hashing import hash_data

def test_digital_signature_sign_verify():
    signer = DigitalSignature()
    data = b"test data"
    signature = signer.sign(data)
    assert signer.verify(data, signature)
    assert not signer.verify(b"tampered data", signature)

def test_encryption_decryption():
    encryptor = SimpleEncryptor()
    data = b"secret data"
    encrypted = encryptor.encrypt(data)
    decrypted = encryptor.decrypt(encrypted)
    assert decrypted == data

def test_hash_data():
    data = "some string"
    hashed = hash_data(data)
    assert isinstance(hashed, str) and len(hashed) == 64
