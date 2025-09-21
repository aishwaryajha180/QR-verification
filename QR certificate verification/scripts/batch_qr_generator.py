import qrcode
import csv
import os

def generate_qr(data: str, filename: str):
    img = qrcode.make(data)
    img.save(filename)
    print(f"QR code saved: {filename}")

def batch_generate_from_csv(csv_filepath, output_dir):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    with open(csv_filepath, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            cert_id = row.get('certificate_id')
            name = row.get('name')
            issued_date = row.get('issued_date')
            expiry_date = row.get('expiry_date')

            qr_data = f"{cert_id}|{name}|{issued_date}|{expiry_date}"
            filename = os.path.join(output_dir, f"{cert_id}.png")
            generate_qr(qr_data, filename)

if __name__ == "__main__":
    csv_file = "certificate_data.csv"    # CSV should have certificate_id, name, issued_date, expiry_date columns
    output_folder = "generated_qrcodes"
    batch_generate_from_csv(csv_file, output_folder)
