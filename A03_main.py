"""
Description: A client program written to verify implementation 
of the Observer Pattern.
"""
__author__ = "ACE Faculty"
__version__ = "1.0.0"
__credits__ = ""

# 1.  Import all BankAccount types using the bank_account package
#     Import date
#     Import Client
from bank_account import ChequingAccount, InvestmentAccount, SavingsAccount 
from datetime import date
from client.client import Client


# 2. Create a Client object with data of your choice.
client1 = Client(2001, "Thea", "Doe", "thea.doe@email.com")   


# 3a. Create a ChequingAccount object with data of your choice, using the client_number 
# of the client created in step 2.
chequing1 = ChequingAccount(7777777, 2001, 1000.0, date(2023, 1, 15), -500.0, 0.05) 


# 3b. Create a SavingsAccount object with data of your choice, using the client_number 
# of the client created in step 2.
savings1 = SavingsAccount(7654321, 2001, 2000.0, date(2023, 2, 20), 1000.0)  


# 4 The ChequingAccount and SavingsAccount objects are 'Subject' objects.
# The Client object is an 'Observer' object.  
# 4a.  Attach the Client object (created in step 1) to the ChequingAccount object (created in step 2).
chequing1.attach(client1)

# 4a.  Attach the Client object (created in step 1) to the SavingsAccount object (created in step 2).
savings1.attach(client1)  


# 5a. Create a second Client object with data of your choice.
client2 = Client(1980, "Celine", "Dion", "celine.dion@email.com") 

# 5b. Create a SavingsAccount object with data of your choice, using the client_number 
# of the client created in this step. 
savings2 = SavingsAccount(1234321, 1980, 5000.0, date(2024, 3, 10), 1000.0) 


# 6. Use the ChequingAccount and SavingsAccount objects created 
# in steps 3 and 5 above to perform transactions (deposits and withdraws) 
# which would cause the Subject (BankAccount) to notify the Observer 
# (Client) as well as transactions that would not 
# cause the Subject to notify the Observer.  Ensure each 
# BankAccount object performs at least 3 transactions.
# REMINDER: the deposit() and withdraw() methods can raise exceptions
# ensure the methods are invoked using proper exception handling such 
# that any exception messages are printed to the console.
try:
    chequing1.deposit(500.0)
except Exception as e:
    print(e) 

try:
    savings1.withdraw(1975.0)
except Exception as e:
    print(e)

try:
    savings2.deposit(100.0)
except Exception as e:
    print(e) 



