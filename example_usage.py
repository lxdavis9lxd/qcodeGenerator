#!/usr/bin/env python3
"""
Example usage of the QR Code Generator
This script demonstrates how to use the qcode_generator module
"""

from qcode_generator import generate_qr_code

# Example 1: Generate a QR code for a corporate laptop
print("Example 1: Corporate Laptop")
print("-" * 50)
generate_qr_code(
    laptop_number="LAP-2024-001",
    organization="Acme Corporation",
    website="https://www.acme.com",
    email="it-support@acme.com",
    output_file="example_corporate_laptop.png"
)

print("\n" + "=" * 50 + "\n")

# Example 2: Generate a QR code for a university laptop
print("Example 2: University Laptop")
print("-" * 50)
generate_qr_code(
    laptop_number="UNI-CS-456",
    organization="State University - Computer Science Dept",
    website="https://cs.stateuniversity.edu",
    email="cshelp@stateuniversity.edu",
    output_file="example_university_laptop.png"
)

print("\n" + "=" * 50 + "\n")

# Example 3: Generate a QR code for a startup laptop
print("Example 3: Startup Laptop")
print("-" * 50)
generate_qr_code(
    laptop_number="DEV-MAC-789",
    organization="TechStart Inc.",
    website="https://www.techstart.io",
    email="admin@techstart.io",
    output_file="example_startup_laptop.png"
)

print("\n" + "=" * 50)
print("\nAll example QR codes have been generated!")
print("Check the following files:")
print("  - example_corporate_laptop.png")
print("  - example_university_laptop.png")
print("  - example_startup_laptop.png")
