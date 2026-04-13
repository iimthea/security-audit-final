""""
Description: A class to manage Chequing Account, extending BankAccount.
"""
__author__ = "Thea Cabacungan"
__version__ = "1.0.0"

from datetime import date
from bank_account.bank_account import BankAccount
from patterns.strategy.overdraft_strategy import OverdraftStrategy 

class ChequingAccount(BankAccount):
    """
    ChequingAccount class: Extends BankAccount class.
    """

    def __init__(self, account_number: int, client_number: int, balance: float, 
                 date_created: date, overdraft_limit: float, overdraft_rate: float):
        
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
            overdraft_limit(float): The maximum amount a balance can be overdrawn 
            (below 0.00) before overdraft fees are applied. 
            overdraft_rate(float): The rate to which overdraft fees will be applied. 
        """
        super().__init__(account_number, client_number, balance, date_created)

        try:
            self.__overdraft_limit = float(overdraft_limit)
        except (ValueError, TypeError):
            self.__overdraft_limit = -100.0

        try:
            self.__overdraft_rate = float(overdraft_rate)
        except (ValueError, TypeError):
            self.__overdraft_rate = 0.05

        self.__strategy = OverdraftStrategy(overdraft_limit, overdraft_rate) 

    def __str__(self) -> str:
        """
        Returns a string representation of the chequing account.
        
        Returns:
            str: A chequing account formatted as a string.
        """ 
        formatted_limit = f"${self.__overdraft_limit:,.2f}"
        formatted_rate = f"{self.__overdraft_rate * 100:.2f}" 

        return (super().__str__()
                + f"Overdraft Limit: {formatted_limit} Overdraft Rate: {formatted_rate}% "
                + f"Account Type: Chequing\n") 
    
    def get_service_charges(self) -> float:
        """
        Calculate the service charges for the chequing account.
        
        Returns:
            float: The calculated service charges for this account.
        """
        return self.__strategy.calculate_service_charges(self) 

    





        
