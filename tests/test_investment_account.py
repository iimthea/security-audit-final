"""
Description: Unit tests for the InvestmentAccount class.
Author: Thea Cabacungan
Usage: To execute all tests in the terminal execute 
the following command:
    python -m unittest tests/test_investment_account.py
"""

import unittest
from datetime import date
from bank_account.investment_account import InvestmentAccount

class TestInvestmentAccount(unittest.TestCase):

    def setUp(self):
        self.account_recent = InvestmentAccount(2341234, 1010, 19329.21, 
                                            date(2024, 1, 1), 1.99)
        self.account_old = InvestmentAccount(1948371, 1010, 11329.65, 
                                            date(2013, 1, 1), 2.00)
        self.account_very_old = InvestmentAccount(1948371, 1010, 11329.65, 
                                            date(2010, 1, 1), 2.00)
        
    def test_init_valid_inputs_attributes_set(self):
        account = InvestmentAccount(2341234, 1010, 19329.21, 
                                   date(2024, 1, 1), 1.99)
        
        self.assertEqual(2341234, account._BankAccount__account_number)
        self.assertEqual(1010, account._BankAccount__client_number)
        self.assertEqual(19329.21, account._BankAccount__balance)
        self.assertEqual(date(2024, 1, 1), account._date_created)
        self.assertEqual(1.99, account._InvestmentAccount__management_fee)

    def test_init_invalid_management_fee(self):
        account = InvestmentAccount(2341234, 1010, 19329.21, 
                                   date(2024, 1, 1), "invalid") 
        
        self.assertEqual(2.55, account._InvestmentAccount__management_fee)

    def test_get_service_charges_date_more_than_10_years_ago(self):
        actual = self.account_very_old.get_service_charges()
        
        self.assertEqual(0.50, round(actual, 2))

    def test_get_service_charges_date_exactly_10_years_ago(self):
        account = InvestmentAccount(2341234, 1010, 19329.21, 
                                   InvestmentAccount.TEN_YEARS_AGO, 2.00)
        actual = account.get_service_charges()
        
        self.assertEqual(0.50, round(actual, 2))

    def test_get_service_charges_date_within_10_years(self):
        account = InvestmentAccount(2341234, 1010, 19329.21, date(2024, 1, 1), 2.00)
        actual = account.get_service_charges()
        
        self.assertEqual(2.50, round(actual, 2)) 

    def test_str_old_account_displays_waived_fee(self):
        expected = ("Account Number: 1948371 Balance: $11,329.65\n"
                   + "Date Created: 2013-01-01 Management Fee: Waived "
                   + "Account Type: Investment\n")
        
        self.assertEqual(expected, str(self.account_old)) 

    def test_str_recent_account_displays_management_fee(self):
        expected = ("Account Number: 2341234 Balance: $19,329.21\n"
                   + "Date Created: 2024-01-01 Management Fee: $1.99 "
                   + "Account Type: Investment\n")
        
        self.assertEqual(expected, str(self.account_recent)) 
 

     

