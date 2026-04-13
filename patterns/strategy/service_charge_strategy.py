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

