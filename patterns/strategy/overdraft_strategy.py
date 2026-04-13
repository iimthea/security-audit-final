"""
Description: A class for OverdraftStrategy. 
"""
__author__ = "Thea Cabacungan"
__version__ = "1.0.0" 

from patterns.strategy.service_charge_strategy import ServiceChargeStrategy
from bank_account.bank_account import BankAccount

class OverdraftStrategy(ServiceChargeStrategy):
    """
    OverdraftStrategy class: calculates service charges based on overdraft 
    limits and rates.
    """
    
    def __init__(self, overdraft_limit: float, overdraft_rate: float):
        """
        Initializes class attributes to corresponding argument values.
        
        Args:
            overdraft_limit (float): The overdraft limit for the account.
            overdraft_rate (float): The rate charged for overdraft. 
        """
        self.__overdraft_limit = overdraft_limit
        self.__overdraft_rate = overdraft_rate
    
    def calculate_service_charges(self, account: BankAccount) -> float:
        """
        Calculate service charges for the bank account based on overdraft.  
        
        Args:
            account (BankAccount): The bank account to calculate 
            service charges.
            
        Returns:
            float: The calculated service charge amount.
        """
        service_charge = self.BASE_SERVICE_CHARGE
        
        if account.balance < self.__overdraft_limit:
            overdraft_amount = self.__overdraft_limit - account.balance
            service_charge = self.BASE_SERVICE_CHARGE + (overdraft_amount * self.__overdraft_rate)
        
        return service_charge 



