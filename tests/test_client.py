"""
Description: Unit tests for the Client class.
Author: ACE Faculty
Usage: To execute all tests in the terminal execute 
the following command:
    python -m unittest tests/test_client.py
"""

import unittest

from client.client import Client

class TestClient(unittest.TestCase): 

    def setUp(self):
        self.client = Client(1010, "Susan", "Clark", "susanclark@pixell.com")

    def test_init_valid_input(self):
        # Act
        client = Client(1010, "Susan", "Clark", "susanclark@pixell.com")

        #Assert
        self.assertEqual(1010, client._Client__client_number) 
        self.assertEqual("Susan", client._Client__first_name)
        self.assertEqual("Clark", client._Client__last_name)
        self.assertEqual("susanclark@pixell.com", client._Client__email_address) 

    def test_init_invalid_client_number_valueerror_raised(self):
        with self.assertRaises(ValueError):
            client = Client("invalid", "Susan", "Clark", 
                            "susanclark@pixell.com")

    def test_init_blank_first_name_valueerror_raised(self):
        with self.assertRaises(ValueError):
            client = Client(1010, "", "Clark", "susanclark@pixell.com") 

    def test_init_blank_last_name_valueerror_raised(self):
        with self.assertRaises(ValueError):
            client = Client(1010, "Susan", "", "susanclark@pixell.com")

    def test_init_invalid_email_address(self):
        client = Client(1010, "Susan", "Clark", "invalid_email")
        self.assertEqual("email@pixell-river.com", client._Client__email_address)  

    def test_client_number_accessor_valid_client_number_returned(self):
        self.assertEqual(1010, self.client.client_number)  

    def test_first_name_accessor_valid_first_name_returned(self):
        #act
        actual = self.client.first_name 
        #assert
        self.assertEqual("Susan", actual)

    def test_last_name_accessor_valid_last_name_returned(self): 
        #act
        actual = self.client.last_name
        #assert
        self.assertEqual("Clark", actual) 

    def test_email_address_accessor_valid_email_returned(self):
        #act
        actual = self.client.email_address
        #assert
        self.assertEqual("susanclark@pixell.com", actual)  

    def test_str_valid_client_formatted_string_returned(self):
        expected = "Clark, Susan [1010] - susanclark@pixell.com" 

        self.assertEqual(expected, str(self.client)) 

    
    


    










    