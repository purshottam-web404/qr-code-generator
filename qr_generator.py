# QR Code Generator
# Creates a QR code from a URL and saves it as a PNG image

import qrcode

# Ask for the URL and remove extra spaces
url = input("Enter the URL: ").strip()

# Stop if the URL is empty
if not url:
    print("Error: URL cannot be empty.")
else:
    filename = input("Enter the filename you want to save as: ").strip()

    # Use a default name if nothing is entered
    if not filename:
        filename = "qrcode"

    # Add the .png extension if it is missing
    if not filename.lower().endswith(".png"):
        filename += ".png"

    # Create the QR code and save it
    img = qrcode.make(url)
    img.save(filename)

    print(f"QR code saved as {filename}")