# Project Architecture - Offline QR Certificate Verification System

## Overview
This project implements an offline system for secure certificate verification using QR codes, digital signatures, and biometric face verification. It is designed for environments with limited or no internet connectivity to prevent fake certificates.

---

## High-Level Architecture


---

## Components

### 1. Frontend
- **index.html, style.css, JS files**  
  User interface enabling certificate upload, entering user information, QR code scanning, and displaying results.
- Integrates camera access and QR code scanning libraries for user convenience.

### 2. Backend (Flask)
- Exposes REST API endpoints for certificate creation, verification, and management.
- Handles QR code generation and scanning through dedicated modules.
- Processes digital signatures and encrypts certificate data.
- Performs biometric face verification using OpenCV.

### 3. Certificates Module
- Defines `CertificateData` model to encapsulate certificate information.
- Manages certificate lifecycle including creation, validation, and revocation.
- Maintains expiry checks and status management.

### 4. Database & Storage
- Uses local SQLite database for storing certificates and metadata.
- Local file storage for face images and QR code images.
- Maintains revocation list to invalidate compromised certificates.

### 5. QR Code Module
- Generates QR codes encoding essential certificate information.
- Decodes scanned QR codes from images to extract certificate data.

### 6. Security Module
- Implements digital signature signing and verification using RSA.
- Data encryption/decryption using symmetric cryptography.
- Hashing sensitive data for tamper detection.
- Biometric face matching via OpenCV (optionally `face-recognition` library).

---

## Data Flow

1. User uploads certificate data and photo via frontend.
2. Backend `CertificateManager` creates certificate object.
3. QR code is generated corresponding to certificate data.
4. User scans QR code; backend decodes data and verifies signature.
5. Face verification compares uploaded photo with certificate face image.
6. Verification results and alerts (e.g., expiry) are sent to frontend.

---

## Technology Stack

| Layer                    | Technology                     |
|--------------------------|--------------------------------|
| Frontend                 | HTML5, CSS3, JavaScript       |
| Backend                  | Python 3.x, Flask             |
| Database                 | SQLite                       |
| QR Code Generation         | `qrcode`, `pyzbar`            |
| Security                 | `cryptography`, RSA, Fernet  |
| Face Recognition (Optional) | OpenCV, dlib, face-recognition |
| Testing                  | `pytest`                     |

---

## Folder Structure Summary


---

This architecture ensures secure, offline, and user-friendly certificate verification adaptable to various offline environments.

