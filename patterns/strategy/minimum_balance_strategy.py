"""
Description: A class for MinimumBalanceStrategy.
"""
__author__ = "Thea Cabacungan"
__version__ = "1.0.0" 

from patterns.strategy.service_charge_strategy import ServiceChargeStrategy
from bank_account.bank_account import BankAccount

class MinimumBalanceStrategy(ServiceChargeStrategy):
    """
    MinimumBalanceStrategy class: calculates service charges based on 
    minimum balance. 
    """
    
    SERVICE_CHARGE_PREMIUM = 2.0
    
    def __init__(self, minimum_balance: float):
        """
        Initializes class attributes to corresponding argument values.
        
        Args:
            minimum_balance (float): The minimum balance required for 
            the account.
        """
        self.__minimum_balance = minimum_balance 
    
    def calculate_service_charges(self, account: BankAccount) -> float:
        """
        Calculate service charges for the bank account based on 
        minimum balance. 
        
        Args:
            account (BankAccount): The bank account to calculate 
            service charges. 
            
        Returns:
            float: The calculated service charge amount.
        """
        if account.balance < self.__minimum_balance:
            return 1.00
        else:
            return self.BASE_SERVICE_CHARGE  