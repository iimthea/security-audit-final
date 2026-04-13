"""
Description: Unit tests for the ChequingAccount class.
Author: Thea Cabacungan
Usage: To execute all tests in the terminal execute 
the following command:
    python -m unittest tests/test_chequing_account.py
"""

import unittest

from datetime import date
from bank_account.chequing_account import ChequingAccount

class TestChequingAccount(unittest.TestCase):

    def setUp(self):
        self.account = ChequingAccount(1234567, 1010, 1559.49, 
                            date(2024, 1, 15), -15.00, 0.05)
        self.account_at_limit = ChequingAccount(1234567, 1010, -100, 
                            date.today(), -100, 0.05)
        self.account_below_limit = ChequingAccount(1234567, 1010, -600, 
                            date.today(), -100, 0.05)
        self.account_above_limit = ChequingAccount(1234567, 1010, 0, 
                            date.today(), -100, 0.05)

    def test_init_valid_inputs_attributes_set(self):
        account = ChequingAccount(1234567, 1010, 1559.49, 
                                    date(2024, 1, 15), -15.00, 0.05)
        
        self.assertEqual(1234567, account._BankAccount__account_number)
        self.assertEqual(1010, account._BankAccount__client_number)
        self.assertEqual(1559.49, account._BankAccount__balance)
        self.assertEqual(date(2024, 1, 15), account._date_created) 
        self.assertEqual(-15.00, account._ChequingAccount__overdraft_limit)
        self.assertEqual(0.05, account._ChequingAccount__overdraft_rate)

    def test_init_invalid_type_overdraft_limit(self):
        account = ChequingAccount(1234567, 1010, 1559.49, 
                                 date(2024, 1, 15), "invalid", 0.05)
        
        self.assertEqual(-100.00, account._ChequingAccount__overdraft_limit) 

    def test_init_invalid_type_overdraft_rate(self):
        account = ChequingAccount(1234567, 1010, 1559.49, 
                                 date(2024, 1, 15), -15.00, "invalid")
        
        self.assertEqual(0.05, account._ChequingAccount__overdraft_rate) 

    def test_init_invalid_date_created_defaults_to_today(self):
        account = ChequingAccount(1234567, 1010, 1559.49, 
                                 "invalid", -15.00, 0.05)
        
        self.assertEqual(date.today(), account._date_created) 

    def test_get_service_charges_balance_greater_than_limit(self):
        actual = self.account_above_limit.get_service_charges()
        
        self.assertEqual(0.50, round(actual, 2)) 

    def test_get_service_charges_balance_less_than_limit(self):
        actual = self.account_below_limit.get_service_charges()
        
        self.assertEqual(25.50, round(actual, 2))

    def test_get_service_charges_balance_equal_to_limit(self):
        actual = self.account_at_limit.get_service_charges()
        
        self.assertEqual(0.50, round(actual, 2))

    def test_str_valid_returns_formatted_string(self):
        expected = ("Account Number: 1234567 Balance: $1,559.49\n"
                   + "Overdraft Limit: $-15.00 Overdraft Rate: 5.00% "
                   + "Account Type: Chequing\n") 
        
        self.assertEqual(expected, str(self.account))  

    

    
  
        
    

