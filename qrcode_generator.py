import qrcode
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_M,
    box_size=10,
    border=4,
)
print("Welcome to My QR Code Generator!")
webAdd = input("What's the URL or Email Address you want to convert to a QR code?\n")

for i in webAdd:
    if i.isspace():
        print("The URL cannot contain spaces. Please try again.")
        exit()
    elif i == "":
        print("The URL cannot be empty. Please try again.")
        exit()
    elif i == "@":
        decision = input("It looks like you've entered an email address. Is that correct? (y/n)\n")
        if decision.lower() == 'y':
            webAdd = "mailto:" + webAdd
        
fileName = input("What would you like to name your QR code file? \n(just use letters and numbers, don't include spaces or file extension)\n")

qr.add_data(webAdd)
qr.make(fit=True)

# can choose the colours for the code using rgb values
img = qr.make_image(fill_color="black", back_color="white")
img.save(fileName + '.png')
print("Your QR code has been generated and saved as " + fileName + ".png. See you next time!")