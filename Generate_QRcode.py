import qrcode
url=input("enter url:").strip()
file_path="C:\\Users\\user\\OneDrive\\Desktop\\qrcode.png"
qr=qrcode.QRCode()
qr.add_data(url)
img=qr.make_image()
img.save(file_path)