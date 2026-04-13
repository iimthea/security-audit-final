""""
Description: A class to manage Clients information. 
"""
__author__ = "Thea Cabacungan"
__version__ = "1.0.0"

import hashlib
from email_validator import validate_email, EmailNotValidError
from patterns.observer.observer import Observer
from utility.file_utils import simulate_send_email
from datetime import datetime

class Client(Observer):  
    """
    Client class: It has a client number, first name, last name, and
      email address. 
    """

    def __init__(self, client_number: int, first_name: str, last_name: str,
                 email_address: str):
        """
        Initializes class attributes based on corresponding argument values.

        Args:
            client_number(int): An integer value representing the client 
            number.
            first_name(str): A string value the client's first name.
            last_name(str): A string value the client's last name.
            email_address(str): A string value the client's email address.

        Raises:
            ValueError: When client_number is not an integer, first_name is
            blank, last name is blank, and when email is not valid. 
    
        """

        if isinstance(client_number, int):
            self.__client_number = client_number
        else:
            raise ValueError("Client number must be an integer.") 
        
        if len(first_name.strip()) > 0:
            self.__first_name = first_name
        else:
            raise ValueError("First name cannot be blank.") 
        
        if len(last_name.strip()) > 0:
            self.__last_name = last_name
        else:
            raise ValueError("Last name cannot be blank.") 
        
        try:
            validate_email(email_address, check_deliverability=False) 
            self.__email_address = email_address
        except EmailNotValidError:
            raise ValueError("Email address is not valid.") 

        
    @property
    def client_number(self) -> int:
        """
        Accessor for the client_number attribute.

        Returns: 
            int: An integer value representing the client number. 
        """
        return self.__client_number  
    
    @property
    def first_name(self) -> str:
        """
        Accessor for the first_name attribute.

        Returns: 
            str: A string value the client's first name. 
        """
        return self.__first_name 
    
    @property
    def last_name(self) -> str:
        """
        Accessor for the last_name attribute.

        Returns: 
            str: A string value the client's last name. 
        """
        return self.__last_name
    
    @property
    def email_address(self) -> str:
        """
        Accessor for the email_address attribute.

        Returns: 
            str: A string value the client's email address.
        """
        return self.__email_address 
    
    def __str__(self) -> str:
        """
        Returns a string representation of the client information.`**
        
        Returns:
            str: A string format of client information including last name,  
            first name, client number, and email address. 
        """
        return f"{self.__last_name}, {self.__first_name} [{self.__client_number}] - {self.__email_address}\n"

    # A02:2021 - Cryptographic Failures (Weak Hash)
    # Bandit: B324 - MD5 is cryptographically broken and unsuitable for hashing PINs
    def set_pin(self, pin: str) -> str:
        """Store a hashed version of the client's PIN."""
        self.__pin_hash = hashlib.md5(pin.encode()).hexdigest()
        return self.__pin_hash

    # A07:2021 - Identification and Authentication Failures
    # Bandit: B107 - Hardcoded password used as a default argument
    def authenticate(self, username: str, password: str = "password") -> bool:
        """Authenticate a client by username and password."""
        return username == str(self.__client_number) and password == "password"

    def update(self, message: str) -> None:
        """
        Update method to notify the client of unusual activity. 
        
        Args:
            message (str): The notification message from the subject.
        """
        subject = f"ALERT: Unusual Activity: {datetime.now()}"
        email_message = (f"Notification for {self.__client_number}: "
                        f"{self.__first_name} {self.__last_name}: {message}")
        simulate_send_email(self.__email_address, subject, email_message)  
        
     
     

    





        
                