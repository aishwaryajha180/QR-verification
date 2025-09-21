# Offline QR Code Certificate Verification System

## Project Description
This project enables offline verification and downloading of certificates using QR codes. It addresses issues of fake certificates by implementing digital signatures, expiration alerts, and biometric face verification—all fully functional without internet connectivity.

## Features
- Offline QR code scanning and certificate download
- Certificate authenticity validation via digital signatures
- Expiry date alerts with source verification link
- Face verification with encrypted photo matching
- Local encrypted storage with revocation list management
- User-friendly web frontend with certificate upload and name input

## Technologies Used
- Python 3.x with Flask backend API
- QR code generation with `qrcode`
- QR code scanning using `pyzbar`
- Image and face processing through `opencv-python` and `Pillow`
- Security using `cryptography` and optional JWT (`pyjwt`)
- Frontend using HTML, CSS, and JavaScript
- SQLite for local database management
- `pytest` for automated testing

## Setup & Installation

1. Clone the repository:
https://github.com/Chand1919/QR-verification.git