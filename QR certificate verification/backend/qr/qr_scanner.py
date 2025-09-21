from pyzbar.pyzbar import decode
from PIL import Image

def scan_qr(image_path: str) -> str:
    img = Image.open(image_path)
    data = decode(img)
    if data:
        return data[0].data.decode('utf-8')
    return None
