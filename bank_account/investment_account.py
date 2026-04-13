"""
Description: A class to manage Investment Account, extending BankAccount.
"""
__author__ = "Thea Cabacungan"
__version__ = "1.0.0"

from datetime import date, timedelta
from bank_account.bank_account import BankAccount
from patterns.strategy.management_fee_strategy import ManagementFeeStrategy 

class InvestmentAccount(BankAccount):
    """
    InvestmentAccount class: Extends BankAccount class.
    """
    TEN_YEARS_AGO = date.today() - timedelta(days = 10 * 365.25)

    def __init__(self, account_number: int, client_number: int, balance: float, 
                 date_created: date, management_fee: float):  
        """
        Initializes class attributes based on corresponding argument values.

        Args:
            account_number(int): An integer value representing the bank
            account number.
            client_number(int): An integer value representing the client number 
            representing the account holder.
            balance(float): A float value representing the current balance of
            the bank account.
            date_created(date): A date representing when the account was created.
            management_fee(float): A flat-rate fee the bank charges for managing 
            the account. 
        """
        super().__init__(account_number, client_number, balance, date_created)

        try:
            self.__management_fee = float(management_fee)
        except (ValueError, TypeError):
            self.__management_fee = 2.55

        self.__strategy = ManagementFeeStrategy(date_created, management_fee)  

    def __str__(self) -> str:
        """
        Returns a string representation of the investment account.
        
        Returns:
            str: An investment account formatted as a string.
        """
        if self._date_created > self.TEN_YEARS_AGO:
            formatted_fee = f"${self.__management_fee:,.2f}"
        else:
            formatted_fee = "Waived" 
        
        return (super().__str__()
                + f"Date Created: {self._date_created} Management Fee: {formatted_fee} "
                + "Account Type: Investment\n")

    def get_service_charges(self) -> float:
        """
        Calculate the service charges for the investment account.

        Returns:
            float: The calculated service charges for the account.
        """ 
        return self.__strategy.calculate_service_charges(self)  