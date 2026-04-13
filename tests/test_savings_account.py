"""
Description: Unit tests for the SavingsAccount class.
Author: Thea Cabacungan
Usage: To execute all tests in the terminal execute 
the following command:
    python -m unittest tests/test_savings_account.py
"""

import unittest
from datetime import date
from bank_account.savings_account import SavingsAccount

class TestSavingsAccount(unittest.TestCase):

    def setUp(self):
        self.account = SavingsAccount(9483914, 1010, 1559.49, 
                                    date(2024, 1, 15), 50.00)
        self.account_above_minimum = SavingsAccount(9483914, 1010, 500.00, 
                                    date.today(), 50.00)
        self.account_at_minimum = SavingsAccount(9483914, 1010, 50.00, 
                                    date.today(), 50.00)
        self.account_below_minimum = SavingsAccount(9483914, 1010, 49.99, 
                                    date.today(), 50.00)
        
    def test_init_valid_inputs_attributes_set(self):
        account = SavingsAccount(9483914, 1010, 1559.49, date(2024, 1, 15), 50.00)
        
        self.assertEqual(9483914, account._BankAccount__account_number)
        self.assertEqual(1010, account._BankAccount__client_number)
        self.assertEqual(1559.49, account._BankAccount__balance)
        self.assertEqual(date(2024, 1, 15), account._date_created)
        self.assertEqual(50.00, account._SavingsAccount__minimum_balance) 

    def test_init_invalid_type_minimum_balance(self):
        account = SavingsAccount(9483914, 1010, 1559.49, 
                                date(2024, 1, 15), "invalid")
        
        self.assertEqual(50.0, account._SavingsAccount__minimum_balance)

    def test_get_service_charges_balance_greater_than_minimum(self):
        actual = self.account_above_minimum.get_service_charges()
        
        self.assertEqual(0.50, round(actual, 2)) 
    
    def test_get_service_charges_balance_equal_to_minimum(self):
        actual = self.account_at_minimum.get_service_charges()
        
        self.assertEqual(0.50, round(actual, 2))

    def test_get_service_charges_balance_less_than_minimum(self):
        actual = self.account_below_minimum.get_service_charges()
        
        self.assertEqual(1.00, round(actual, 2)) 

    def test_str_valid_returns_formatted_string(self):
        expected = ("Account Number: 9483914 Balance: $1,559.49\n"
                   + "Minimum Balance: $50.00 "
                   + "Account Type: Savings\n")
        
        self.assertEqual(expected, str(self.account))  
