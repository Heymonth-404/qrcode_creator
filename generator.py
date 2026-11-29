
import qrcode

# Get website link from user
website = input("Enter website link: ")

# Generate QR code
qr = qrcode.make(website)

# Save QR code as image
qr.save("my_qrcode.png")

print("QR Code generated successfully!")
