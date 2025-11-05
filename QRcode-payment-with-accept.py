# QR Code Payment with Accept
import qrcode

# taking UPI ID as a input

upi_id = input("Enter your UPI ID = ")

# upi://pay?pa=yourupiid@bank&pn=YourName&am=Amount&cu=CurrencyCode&tn=massage

# Defining the payment URL based on the UPI ID and Payment App
# You can modify these URLs based on the payment apps you want to support

phonepe_url = f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234'
paytm_url = f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234'
google_pay_url = f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234'

# creating QR codes for each payment app
phonepe_qr = qrcode.make(phonepe_url)
paytm_qr = qrcode.make(paytm_url)
google_pay_qr = qrcode.make(google_pay_url)


#save the QR codes as image files
phonepe_qr.save("phonepe_qr.png")
paytm_qr.save("paytm_qr.png")
google_pay_qr.save("google_pay_qr.png")


# display the QR codes (you may need to install PIL/Pillow library) & ( you may need an image viewer to open these files)
phonepe_qr.show()   
paytm_qr.show()
google_pay_qr.show()