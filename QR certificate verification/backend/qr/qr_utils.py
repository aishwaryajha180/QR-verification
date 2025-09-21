def prepare_qr_data(certificate_obj):
    return f"{certificate_obj.certificate_id}|{certificate_obj.name}|{certificate_obj.issued_date}|{certificate_obj.expiry_date}"
