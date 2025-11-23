import qrcode
def generate_qr_code(file_path="C:\\Users\\Harshit\\OneDrive\\Desktop\\qr_folder\\qr_code.png", url=None):
    file_path="C:\\Users\\Harshit\\OneDrive\\Desktop\\qr_folder\\qr_code.png"
    url_qr=input("Enter the URL to make the qr code for:").strip()
    qr=qrcode.QRCode()
    qr.add_data(url)
    img=qr.make_image(fill='black', back_color='white')
    img.save(file_path)
    print(f"QR Code saved at {file_path}")
generate_qr_code()
