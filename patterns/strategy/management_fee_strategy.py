"""
Description: A class for ManagementFeeStrategy.
"""
__author__ = "Thea Cabacungan"
__version__ = "1.0.0" 

from datetime import date, timedelta
from patterns.strategy.service_charge_strategy import ServiceChargeStrategy
from bank_account.bank_account import BankAccount 

class ManagementFeeStrategy(ServiceChargeStrategy):
    """
    ManagementFeeStrategy class: calculates service charges based on 
    management fees and account age. 
    """
    
    TEN_YEARS_AGO = date.today() - timedelta(days=10 * 365.25)
    
    def __init__(self, date_created: date, management_fee: float):
        """
        Initializes class attributes to corresponding argument values.
        
        Args:
            date_created (date): The date the account was created.
            management_fee (float): The management fee for the account.
        """
        self.__date_created = date_created
        self.__management_fee = management_fee
    
    def calculate_service_charges(self, account: BankAccount) -> float:
        """
        Calculate service charges for the bank account based on 
        management fees and account age. 
        
        Args:
            account (BankAccount): The bank account to calculate 
            service charges.
            
        Returns:
            float: The calculated service charge amount.
        """
        service_charge = self.BASE_SERVICE_CHARGE
        
        if account._date_created > self.TEN_YEARS_AGO:
            service_charge = self.BASE_SERVICE_CHARGE + self.__management_fee
        
        return service_charge 
        