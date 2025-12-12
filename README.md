📲 QR Code Generator using Python

This is a simple Python-based utility that generates QR codes from any given URL. The generated QR code is saved as an image file (.png) for easy sharing or printing.

🔹 Features

Generate QR codes from URLs

Validates URL before generating

Saves QR code as PNG

Automatically adds .png extension if missing

Alerts if file already exists

Clean & modular code

🔹 Technologies Used

Python 3

qrcode library

validators library

🔹 Installation

Install required dependencies:

pip install qrcode
pip install validators

🔹 How to Run
python qr_generator.py

Input:

URL

Output filename

Sample:
Enter the URL: https://google.com
Enter file name to save as: myqr
✅ QR code saved successfully as: myqr.png


🖼 Result: myqr.png

🔹 Project Structure
📂 qr-code-generator
 ┣ 📄 qr_generator.py
 ┗ 📄 README.md

🔹 Sample QR Output (Example)
+-------------------+
| █ ▄ █ ▄ █ ▄ █ ▄ █ |
| ▄ █ ▄ █ ▄ █ ▄ █ ▄ |
| █ ▄ █ ▄ █ ▄ █ ▄ █ |
| ▄ █ ▄ █ ▄ █ ▄ █ ▄ |
+-------------------+

🔹 Future Enhancements

Custom QR size

Custom colors

Logo in center of QR

GUI version using Tkinter

Save to a custom folder

Generate multiple QR codes in batch
