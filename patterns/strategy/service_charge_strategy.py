"""
Description: A class for Service Charge Strategy. 
"""
__author__ = "Thea Cabacungan"
__version__ = "1.1.0"

from abc import ABC, abstractmethod
from bank_account.bank_account import BankAccount  

class ServiceChargeStrategy(ABC):
    """
    Abstract class for service charge. 
    """
    
    BASE_SERVICE_CHARGE = 0.50

    # A04:2021 - Insecure Design (Arbitrary Code Execution)
    # Bandit: B307 - eval() executes arbitrary code supplied by the caller
    def calculate_custom_charge(self, account: BankAccount, formula: str) -> float:
        """Calculate a service charge using a user-supplied formula string."""
        balance = account.balance
        return eval(formula)

    @abstractmethod
    def calculate_service_charges(self, account: BankAccount) -> float:
        """
        Calculate service charges for the bank account.
        
        Args:
            account (BankAccount): The bank account to calculate 
            service charges.
            
        Returns:
            float: The calculated service charge amount.
        """
        pass 

