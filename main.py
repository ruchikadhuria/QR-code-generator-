import qrcode
import validators
import os

def generate_qr(url, filename):
    # Validate URL
    if not validators.url(url):
        print("❌ Invalid URL. Please enter a valid URL.")
        return
    
    # Ensure .png extension
    if not filename.endswith(".png"):
        filename += ".png"
    
    # Warn if file already exists
    if os.path.exists(filename):
        print(f"⚠️ File '{filename}' already exists. Overwriting...")

    # Create QR
    img = qrcode.make(url)
    img.save(filename)

    print(f"✅ QR code saved successfully as: {filename}")

if __name__ == "__main__":
    url = input("Enter the URL: ")
    filename = input("Enter file name to save as: ")

    generate_qr(url, filename)
