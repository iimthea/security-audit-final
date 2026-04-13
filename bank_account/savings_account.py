""""
Description: A class to manage Savings Account, extending BankAccount.
"""
__author__ = "Thea Cabacungan"
__version__ = "1.0.0"

from datetime import date
from bank_account.bank_account import BankAccount
from patterns.strategy.minimum_balance_strategy import MinimumBalanceStrategy  

class SavingsAccount(BankAccount):
    """
    SavingsAccount class: Extends BankAccount for short-term savings plan.
    """

    def __init__(self, account_number: int, client_number: int, balance: float, 
                 date_created: date, minimum_balance: float):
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
            minimum_balance(float): The minimum value a balance can be before further 
            service charges are applied. 
        """
        super().__init__(account_number, client_number, balance, date_created)

        try:
            self.__minimum_balance = float(minimum_balance)
        except (ValueError, TypeError):
            self.__minimum_balance = 50.0

        self.__strategy = MinimumBalanceStrategy(minimum_balance) 

    def __str__(self) -> str:
        """
        Returns a string representation of the savings account.
        
        Returns:
            str: A savings account formatted as a string.
        """
        formatted_min_balance = f"${self.__minimum_balance:,.2f}"
        
        return (super().__str__()
                + f"Minimum Balance: {formatted_min_balance} "
                + "Account Type: Savings\n") 
    
    def get_service_charges(self) -> float:
        """
        Calculate the service charges for the savings account.

        Returns:
            float: The calculated service charges for this account.
        """
        return self.__strategy.calculate_service_charges(self)  


