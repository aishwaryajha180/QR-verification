# User Manual - Offline QR Certificate Verification System

## Introduction
This manual guides end-users on how to operate the Offline QR Certificate Verification System for validating certificates, downloading them, and ensuring their authenticity using QR codes and face verification.

---

## System Requirements
- Desktop or mobile device with camera support
- Web browser (Chrome, Firefox recommended)
- Internet connection NOT required for verification (fully offline operation)

---

## Getting Started

### Launching the Application
1. Open `index.html` from the `frontend` folder in your web browser.
2. The homepage will load showing options to upload certificates and scan QR codes.

---

## Uploading Certificates

1. Click on the **Upload Certificate** button.
2. Select the certificate file (PDF, image, or data file).
3. Provide your full name and other requested details.
4. Upload a clear face photo that matches the certificate.
5. Click **Submit** to register the certificate in the system.

---

## Generating QR Code

- After certificate upload, the system will generate a QR code.
- Save or print this QR code as your offline certificate identifier.
- This QR code stores encrypted certificate data for verification.

---

## Verifying Certificates

1. Use the **Scan QR Code** feature.
2. Scan the QR code from printed certificates or digital screens.
3. The system will decode and verify the certificate details offline.
4. Face verification will match the live face image with the stored photo.
5. After verification, the system shows the certificate status, expiry alerts, and authenticity confirmation.

---

## Revocation and Expiry Alerts

- Expired certificates will trigger an alert during verification.
- Revoked certificates will be flagged and cannot be verified as authentic.
- Always ensure your certificate is up to date and valid.

---

## Troubleshooting

**Q:** QR code scanner is not working.  
**A:** Ensure camera permissions are enabled in your browser. Try good lighting conditions for better scanning.

**Q:** Face verification fails unexpectedly.  
**A:** Use a clear, recent photo matching your certificate. Avoid obstructions and poor lighting.

**Q:** Certificate not found in database.  
**A:** The certificate might not be registered or improperly uploaded. Re-upload with correct details.

---

## Contact and Support

For any issues or assistance, please contact the support team at:  
support@example.com

---

## Notes

- Keep your face photos and certificate data private and secure.
- This system is intended for offline verification without relying on internet connectivity.
- Regularly update your certificates to avoid expiry issues.

---

End of User Manual
