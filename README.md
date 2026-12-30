# QR Code Generator

A simple Python program that turns a URL into a QR code and saves it as a PNG image.

## Features

- Create a QR code from any URL
- Choose your own file name
- Adds `.png` to the file name if you forget
- Shows an error if the URL is empty

## Requirements

- Python 3
- `qrcode` library with Pillow

## Installation

```bash
pip install -r requirements.txt
```

## How to Run

```bash
python qr_generator.py
```

## Example

```
Enter the URL: https://github.com
Enter the filename you want to save as: github
QR code saved as github.png
```