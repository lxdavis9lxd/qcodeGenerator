# QR Code Generator for Laptop Information

A simple Python-based QR code generator that creates QR codes containing laptop information including:
- Laptop Number
- Organization
- Website
- Email address

## Features

- Generate QR codes with laptop identification information
- Command-line interface for easy use
- Customizable output filename
- Clear encoding of all required fields

## Installation

1. Clone this repository:
```bash
git clone https://github.com/lxdavis9lxd/qcodeGenerator.git
cd qcodeGenerator
```

2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Command Line

Generate a QR code with all required information:

```bash
python qcode_generator.py \
  --laptop-number "LAP-12345" \
  --organization "Acme Corporation" \
  --website "https://www.acme.com" \
  --email "support@acme.com"
```

Or using short options:

```bash
python qcode_generator.py \
  -l "LAP-12345" \
  -o "Acme Corporation" \
  -w "https://www.acme.com" \
  -e "support@acme.com"
```

Specify a custom output filename:

```bash
python qcode_generator.py \
  -l "LAP-12345" \
  -o "Acme Corporation" \
  -w "https://www.acme.com" \
  -e "support@acme.com" \
  -f "my_laptop_qr.png"
```

### As a Python Module

You can also import and use the generator in your Python code:

```python
from qcode_generator import generate_qr_code

# Generate a QR code
qr_data = generate_qr_code(
    laptop_number="LAP-12345",
    organization="Acme Corporation",
    website="https://www.acme.com",
    email="support@acme.com",
    output_file="laptop_qr.png"
)
```

## Output

The generated QR code will contain the following information in a readable format:

```
Laptop Number: LAP-12345
Organization: Acme Corporation
Website: https://www.acme.com
Email: support@acme.com
```

## Requirements

- Python 3.6+
- qrcode[pil] >= 7.0
- Pillow >= 9.0

## License

MIT License