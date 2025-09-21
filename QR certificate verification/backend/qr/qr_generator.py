import qrcode

def generate_qr(data: str, filename: str) -> str:
    img = qrcode.make(data)
    img.save(filename)
    return filename

