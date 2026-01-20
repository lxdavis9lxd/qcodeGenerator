#!/usr/bin/env python3
"""
QR Code Generator for Laptop Information
Generates QR codes containing Laptop Number, Organization, Website, and Email
"""

import qrcode
import argparse
import sys


def generate_qr_code(laptop_number, organization, website, email, output_file="laptop_qr.png"):
    """
    Generate a QR code containing laptop information.
    
    Args:
        laptop_number (str): The laptop identification number
        organization (str): The organization name
        website (str): The organization's website URL
        email (str): Contact email address
        output_file (str): Output filename for the QR code image
    
    Returns:
        str: The data encoded in the QR code
    """
    # Format the data to be encoded in the QR code
    qr_data = f"""Laptop Number: {laptop_number}
Organization: {organization}
Website: {website}
Email: {email}"""
    
    # Create QR code instance
    qr = qrcode.QRCode(
        version=1,  # Controls the size of the QR code
        error_correction=qrcode.constants.ERROR_CORRECT_M,  # Medium error correction for durability
        box_size=10,
        border=4,
    )
    
    # Add data to the QR code
    qr.add_data(qr_data)
    qr.make(fit=True)
    
    # Create an image from the QR code
    img = qr.make_image(fill_color="black", back_color="white")
    
    # Save the image
    img.save(output_file)
    
    print(f"QR code generated successfully: {output_file}")
    print(f"\nEncoded data:")
    print(qr_data)
    
    return qr_data


def main():
    """Main function to handle command-line arguments and generate QR code."""
    parser = argparse.ArgumentParser(
        description="Generate QR codes with laptop information"
    )
    parser.add_argument(
        "-l", "--laptop-number",
        required=True,
        help="Laptop identification number"
    )
    parser.add_argument(
        "-o", "--organization",
        required=True,
        help="Organization name"
    )
    parser.add_argument(
        "-w", "--website",
        required=True,
        help="Organization website URL"
    )
    parser.add_argument(
        "-e", "--email",
        required=True,
        help="Contact email address"
    )
    parser.add_argument(
        "-f", "--output-file",
        default="laptop_qr.png",
        help="Output filename for QR code (default: laptop_qr.png)"
    )
    
    args = parser.parse_args()
    
    try:
        generate_qr_code(
            laptop_number=args.laptop_number,
            organization=args.organization,
            website=args.website,
            email=args.email,
            output_file=args.output_file
        )
        return 0
    except PermissionError as e:
        print(f"Error: Permission denied when writing to file: {e}", file=sys.stderr)
        return 1
    except FileNotFoundError as e:
        print(f"Error: Invalid output path: {e}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"Error generating QR code: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
