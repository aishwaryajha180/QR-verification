# API Reference for QR Certificate Verification

## POST /api/verify
- Description: Verifies a given certificate's authenticity offline.
- Request Body:
{
"certificate_id": "CERT12345",
"qr_data": "base64-encoded-string",
"face_image": "base64-encoded-image"
}