#!/usr/bin/env python3
"""
Unit tests for QR Code Generator
"""

import unittest
import os
from qcode_generator import generate_qr_code


class TestQRCodeGenerator(unittest.TestCase):
    """Test cases for QR code generator functionality"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.test_output = "test_qr_code.png"
        self.laptop_number = "LAP-12345"
        self.organization = "Test Organization"
        self.website = "https://www.test.com"
        self.email = "test@test.com"
    
    def tearDown(self):
        """Clean up test files"""
        if os.path.exists(self.test_output):
            os.remove(self.test_output)
    
    def test_generate_qr_code_creates_file(self):
        """Test that QR code file is created"""
        generate_qr_code(
            laptop_number=self.laptop_number,
            organization=self.organization,
            website=self.website,
            email=self.email,
            output_file=self.test_output
        )
        self.assertTrue(os.path.exists(self.test_output))
    
    def test_generate_qr_code_returns_correct_data(self):
        """Test that the returned data contains all fields"""
        qr_data = generate_qr_code(
            laptop_number=self.laptop_number,
            organization=self.organization,
            website=self.website,
            email=self.email,
            output_file=self.test_output
        )
        
        self.assertIn(f"Laptop Number: {self.laptop_number}", qr_data)
        self.assertIn(f"Organization: {self.organization}", qr_data)
        self.assertIn(f"Website: {self.website}", qr_data)
        self.assertIn(f"Email: {self.email}", qr_data)
    
    def test_generate_qr_code_with_special_characters(self):
        """Test QR code generation with special characters"""
        special_laptop = "LAP-2024-#001"
        special_org = "Test & Co."
        special_website = "https://www.test.com/path?query=value"
        special_email = "test+user@test.com"
        
        qr_data = generate_qr_code(
            laptop_number=special_laptop,
            organization=special_org,
            website=special_website,
            email=special_email,
            output_file=self.test_output
        )
        
        self.assertTrue(os.path.exists(self.test_output))
        self.assertIn(special_laptop, qr_data)
        self.assertIn(special_org, qr_data)
        self.assertIn(special_website, qr_data)
        self.assertIn(special_email, qr_data)


if __name__ == "__main__":
    unittest.main()
