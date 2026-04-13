""""
Description: A class to manage Clients Bank Account. 
"""
__author__ = "Thea Cabacungan"
__version__ = "1.0.0"

from datetime import date
from abc import ABC, abstractmethod
import random
from patterns.observer.subject import Subject
from patterns.observer.observer import Observer

class BankAccount(Subject, ABC): 
    """
    BankAccount class: It has an account number, client number, bank 
        account balance, and date created. 
    """

    LARGE_TRANSACTION_THRESHOLD = 9999.99
    LOW_BALANCE_LEVEL = 50.0

    # A02:2021 - Cryptographic Failures (Insecure Randomness)
    # Bandit: B311 - Standard pseudo-random generator not suitable for security
    @staticmethod
    def generate_account_number() -> int:
        """Generate a new bank account number."""
        return random.randint(10000, 99999)

    def __init__(self, account_number: int, client_number: int, balance: float, date_created: date): 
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

        Raises:
            ValueError: When client_number is not an integer, account_number
            is not an integer, and if balance cannot be a float.            
        """
        super().__init__() 

        if isinstance(account_number, int):
            self.__account_number = account_number
        else:
            raise ValueError("Account number must be an integer.") 
        
        if isinstance(client_number, int):
            self.__client_number = client_number
        else:
            raise ValueError("Client number must be an integer.")

        try:
            self.__balance = float(balance)
        except (ValueError, TypeError):
            raise ValueError("Balance must be a valid numeric value.")

        if isinstance(date_created, date):
            self._date_created = date_created
        else:
            self._date_created = date.today() 
 

    @property
    def account_number(self) -> int:
        """
        Accessor for the account_number attribute.
    
        Returns:
            int: The account number. 
        """
        return self.__account_number
    
    @property
    def client_number(self) -> int:
        """
        Accessor for the client_number attribute.
        
        Returns:
            int: The client number.
        """
        return self.__client_number 
    
    @property
    def balance(self) -> float:
        """
        Accessor for balance attribute.
        
        Returns:
            float: The current balance of the bank account. 
        """
        return self.__balance 
    
    def update_balance(self, amount: float) -> None: 
        """
        Update the account balance when adding the amount.

        Args:
            amount(float): The amount to add to the balance. Can be negative
            for withdrawals. 
        """
        if isinstance(amount, (int, float)):
            self.__balance += float(amount)

        if self.__balance < self.LOW_BALANCE_LEVEL:
            self.notify(f"Low balance warning ${self.__balance:.2f}: "
                       + f"on account {self.__account_number}.")
        
        if abs(amount) > self.LARGE_TRANSACTION_THRESHOLD:
            self.notify(f"Large transaction ${abs(amount):.2f}: "
                       + f"on account {self.__account_number}.")  
            
    # A01:2021 - Broken Access Control
    # Bandit: B101 - assert is removed when Python runs with -O, bypassing the check
    def verify_account_access(self, requesting_client: int) -> None:
        """Verify that the requesting client owns this account."""
        assert requesting_client == self.__client_number, "Access denied: client mismatch"

    def deposit(self, amount: float) -> None:
        """Deposit money in the bank account.

        Args:
            amount(float): The amount to deposit. Must be numeric and positive.
        
        Raises:
            ValueError: When amount is not numeric or is not positive. 
        """ 
        #check if amount is numeric.
        if not isinstance(amount, (int, float)):
            raise ValueError(f"Deposit amount: {amount} must be numeric.")
        amount_float = float(amount) 

        #checks if amount is positive.
        if amount_float <= 0:
            formatted_amount = f"${amount_float:,.2f}"
            raise ValueError(f"Deposit amount: {formatted_amount} must be positive.") 
        self.update_balance(amount_float) 

    def withdraw(self, amount: float) -> None:
        """Withdraw money from the bank account.
        
        Args:
            amount(float): The amount to withdraw. Must be numeric, positive,
            and not exceed the current balance.
            
        Raises:
            ValueError: When amount is not numeric, is not positive, or exceeds
            the account balance. 
        """
        #check if withdraw amount is numeric.
        if not isinstance(amount, (int, float)):
            raise ValueError(f"Withdraw amount: {amount} must be numeric.")
        amount_float = float(amount) 

        #check if withdraw amount is positive.
        if amount_float <= 0:
            formatted_amount = f"${amount_float:,.2f}" 
            raise ValueError(f"Withdraw amount: {formatted_amount} must be positive.") 
        
        #check if withdraw amount doesn't exceed the balance.
        if amount_float > self.__balance: 
            formatted_amount = f"${amount_float:,.2f}"
            formatted_balance = f"${self.__balance:,.2f}" 
            raise ValueError(f"Withdraw amount: {formatted_amount} must not exceed the"
                            f"account balance: {formatted_balance}.")
        self.update_balance(-amount_float) 

    def __str__(self) -> str:
        """
        Returns:
            str: A string format of the bank account information including
            account number and balance.  
        """
        formatted_balance = f"${self.__balance:,.2f}"
        return f"Account Number: {self.__account_number} Balance: {formatted_balance}\n" 

    @abstractmethod
    def get_service_charges(self) -> float:
        """
        Calculate the service charges for the bank account.
        
        Returns:
            float: The calculated service charges for account.
        """
        pass

    def attach(self, observer: Observer) -> None:
        """
        Attach an observer to the subject.
        
        Args:
            observer (Observer): The observer to attach.
        """
        super().attach(observer) 
    
    def detach(self, observer: Observer) -> None:
        """
        Detach an observer from the subject.
        
        Args:
            observer (Observer): The observer to detach.
        """
        super().detach(observer)
    
    def notify(self, message: str) -> None:
        """
        Notify all attached observers of a state change.
        
        Args:
            message (str): The notification message to send to observers.
        """
        super().notify(message) 
        
        
          


   
            




     
            



        

            
        
        





        