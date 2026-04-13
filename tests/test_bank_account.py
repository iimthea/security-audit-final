"""
Description: Unit tests for the BankAccount class.
Author: ACE Faculty
Usage: To execute all tests in the terminal execute 
the following command:
    python -m unittest tests/test_bank_account.py
"""

import unittest

from bank_account.bank_account import BankAccount  

class TestBankAccount(unittest.TestCase):

    def setUp(self):
        self.bank_account = BankAccount(20019, 1010, 6764.67)

    def test_init_valid_input(self):
        # Act
        bank_account = BankAccount(20019, 1010, 6764.67)

        # Assert
        self.assertEqual(20019, bank_account._BankAccount__account_number) 
        self.assertEqual(1010, bank_account._BankAccount__client_number)  
        self.assertEqual(6764.67, bank_account._BankAccount__balance)  

    def test_init_non_numeric_balance_valueerror_raised(self):
        with self.assertRaises(ValueError):
            BankAccount(20019, 1010, "invalid")

    def test_init_non_numeric_account_number_valueerror_raised(self):
        with self.assertRaises(ValueError):
            BankAccount("20019", 1010, 6764.67) 

    def test_init_non_numeric_client_number_valueerror_raised(self):
        with self.assertRaises(ValueError):
            BankAccount(20019, "1010", 6764.67)

    def test_account_number_accessor_valid_account_number_returned(self):
        # Act
        actual = self.bank_account.account_number
        # Assert
        self.assertEqual(20019, actual) 

    def test_client_number_accessor_valid_client_number_returned(self):
        # Act
        actual = self.bank_account.client_number
        # Assert
        self.assertEqual(1010, actual)

    def test_balance_accessor_valid_balance_returned(self):
        # Act
        actual = self.bank_account.balance
        # Assert
        self.assertEqual(6764.67, actual)

    def test_update_balance_positive_amount_balance_increased(self):
        # Arrange
        initial_balance = self.bank_account.balance
        # Act
        self.bank_account.update_balance(1000.50)
        # Assert
        self.assertEqual(initial_balance + 1000.50, self.bank_account.balance)

    def test_update_balance_negative_amount_balance_decreased(self):
        # Arrange
        initial_balance = self.bank_account.balance
        # Act
        self.bank_account.update_balance(-500.00)
        # Assert
        self.assertEqual(initial_balance - 500.00, self.bank_account.balance) 

    def test_update_balance_non_numeric_amount_balance_unchanged(self):
        # Arrange
        initial_balance = self.bank_account.balance
        # Act
        self.bank_account.update_balance("invalid")
        # Assert
        self.assertEqual(initial_balance, self.bank_account.balance)

    def test_deposit_valid_amount_balance_increased(self):
        # Arrange
        initial_balance = self.bank_account.balance
        # Act
        self.bank_account.deposit(1000.50)
        # Assert
        self.assertEqual(initial_balance + 1000.50, self.bank_account.balance)  

    def test_deposit_negative_amount_valueerror_raised(self):
        with self.assertRaises(ValueError):
            self.bank_account.deposit(-100.00)

    def test_withdraw_valid_amount_balance_decreased(self):
        # Arrange
        initial_balance = self.bank_account.balance
        # Act
        self.bank_account.withdraw(500.00)
        # Assert
        self.assertEqual(initial_balance - 500.00, self.bank_account.balance) 

    def test_withdraw_negative_amount_valueerror_raised(self):
        with self.assertRaises(ValueError):
            self.bank_account.withdraw(-100.00)

    def test_withdraw_exceeds_balance_valueerror_raised(self):
        with self.assertRaises(ValueError):
            self.bank_account.withdraw(10000.00) 

    def test_str_valid_format_returned(self):
        # Act
        actual = str(self.bank_account)
        # Assert
        expected = "Account Number: 20019 Balance: $6,764.67\n"
        self.assertEqual(expected, actual) 




     
