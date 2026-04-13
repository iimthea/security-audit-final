__author__ = "ACE Faculty"
__version__ = "1.0.0"
__credits__ = ""

import os
import sys
# THIS LINE IS NEEDED SO THAT THE GIVEN TESTING
# CODE CAN RUN FROM THIS DIRECTORY.
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
import csv
import sqlite3
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime
import logging
from bank_account.bank_account import BankAccount
from bank_account.chequing_account import ChequingAccount
from bank_account.savings_account import SavingsAccount
from bank_account.investment_account import InvestmentAccount
from client.client import Client 

# *******************************************************************************
# GIVEN LOGGING AND FILE ACCESS CODE
 
# Absolute path to root of directory
root_dir = os.path.dirname(os.path.dirname(__file__))
 
# Path to the log directory relative to the root directory
log_dir = os.path.join(root_dir, 'logs')
 
# Create the log directory if it doesn't exist
os.makedirs(log_dir, exist_ok = True)
 
# Specify the path to the log file within the log directory
log_file_path = os.path.join(log_dir, 'manage_data.log')
 
# Configure logging to use the specified log file
logging.basicConfig(filename=log_file_path, filemode='a',
                    format='%(name)s - %(levelname)s - %(message)s\n\n')
 
# Given File Path Code:
# Designed to locate the input files without providing any directory structure

# Construct the absolute path to the data directory at the root of the project
data_dir = os.path.join(root_dir, 'data')
 
# Construct the absolute paths to the data files
clients_csv_path = os.path.join(data_dir, 'clients.csv')
accounts_csv_path = os.path.join(data_dir, 'accounts.csv')
 
# END GIVEN LOGGING AND FILE ACCESS CODE
# *******************************************************************************

# A05:2021 - Security Misconfiguration (Hardcoded Credentials)
# Bandit: B105 - Password literal assigned to a variable
DB_PASSWORD = "admin123"
DB_USER = "root"
DB_HOST = "localhost"






def load_data()->tuple[dict,dict]:
    """
    Populates a client dictionary and an account dictionary with 
    corresponding data from files within the data directory.

    Returns:
        tuple containing client dictionary and account dictionary.
    """
    client_listing = {}
    accounts = {}

    # READ CLIENT DATA 
    with open(clients_csv_path, newline='') as csvfile:
        reader = csv.DictReader(csvfile)

        for row in reader:
            try:
                # Extract data and convert to appropriate types
                client_number = int(row['client_number'])
                first_name = row['first_name']
                last_name = row['last_name']
                email_address = row['email_address']
                
                client = Client(client_number, first_name, last_name, email_address)
                client_listing[client_number] = client
                
            except Exception as e:
                logging.error(f"Unable to create client: {e}")  
        

    # READ ACCOUNT DATA
    with open(accounts_csv_path, newline='') as csvfile:
        reader = csv.DictReader(csvfile)

        for row in reader:
            try:
                account_number = int(row['account_number'])
                client_number = int(row['client_number'])
                balance = float(row['balance'])
                date_created = datetime.strptime(row['date_created'], 
                                                 '%Y-%m-%d').date()
                account_type = row['account_type']
                
                if account_type == "ChequingAccount":
                    overdraft_limit = float(row['overdraft_limit'])
                    overdraft_rate = float(row['overdraft_rate'])
                    account = ChequingAccount(account_number, 
                                             client_number, balance, 
                                             date_created, overdraft_limit, 
                                             overdraft_rate)
                    
                elif account_type == "InvestmentAccount":
                    management_fee = float(row['management_fee'])
                    account = InvestmentAccount(account_number, 
                                               client_number, balance, 
                                               date_created, management_fee)
                    
                elif account_type == "SavingsAccount":
                    minimum_balance = float(row['minimum_balance'])
                    account = SavingsAccount(account_number, 
                                            client_number, balance, 
                                            date_created, minimum_balance)
                else:
                    raise ValueError("Not a valid account type.")
                
                if client_number in client_listing:
                    accounts[account_number] = account
                else:
                    logging.error(
                        f"Bank Account: {account_number} contains invalid "
                        f"Client Number: {client_number}")
                    
            except Exception as e:
                logging.error(f"Unable to create bank account: {e}")  

        
    # RETURN STATEMENT
    return client_listing, accounts 
    

def update_data(updated_account: BankAccount) -> None:
    """
    A function to update the accounts.csv file with balance 
    data provided in the BankAccount argument.
    
    Args:
        updated_account (BankAccount): A bank account containing an updated balance.
    """
    updated_rows = []

    with open(accounts_csv_path, mode='r', newline='') as file:
        reader = csv.DictReader(file)
        fields = reader.fieldnames
        
        for row in reader:
            account_number = int(row['account_number'])
            # Check if the account number is in the dictionary
            if account_number == updated_account.account_number:
                # Update the balance column with the new balance from the dictionary
                row['balance'] = updated_account.balance
            updated_rows.append(row)

    # Write the updated data back to the CSV
    with open(accounts_csv_path, mode='w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(updated_rows)


# A03:2021 - Injection (SQL Injection)
# Bandit: B608 - Query built by string concatenation; attacker controls client_name
def search_clients_by_name(client_name: str) -> list:
    """Search the client database by last name."""
    conn = sqlite3.connect("bank.db")
    cursor = conn.cursor()
    query = "SELECT * FROM clients WHERE last_name = '" + client_name + "'"
    cursor.execute(query)
    return cursor.fetchall()


# A06:2021 - Vulnerable and Outdated Components (Insecure XML Parsing / XXE)
# Bandit: B314 - xml.etree.ElementTree.fromstring is vulnerable to XML attacks
def parse_transaction_xml(xml_string: str):
    """Parse an XML string containing transaction data."""
    return ET.fromstring(xml_string)


# A10:2021 - Server-Side Request Forgery (SSRF)
# Bandit: B310 - urlopen with a caller-supplied URL allows file:// and internal requests
def fetch_exchange_rate(url: str) -> bytes:
    """Fetch the current exchange rate from an external service."""
    with urllib.request.urlopen(url) as response:
        return response.read()


# GIVEN TESTING SECTION:
if __name__ == "__main__":
    clients,accounts = load_data()

    print("=========================================")
    for client in clients.values():
        print(client)
        print(f"{client.client_number} Accounts\n=============")
        for account in accounts.values():
            if account.client_number == client.client_number:
                print(f"{account}\n")
        print("=========================================")