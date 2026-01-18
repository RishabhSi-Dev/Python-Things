import qrcode
data = input("Enter website link here: ")
web = input("Enter website's name: ")
qr = qrcode.make(data)
qr.save(f"{web}_qr.jpg")
print(f"QR code saved as {web}_qr.jpg")