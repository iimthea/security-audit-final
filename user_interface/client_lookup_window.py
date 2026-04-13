__author__ = "ACE Faculty"
__version__ = "1.0.0"
__credits__ = ""

from PySide6.QtWidgets import QTableWidgetItem, QMessageBox
from PySide6.QtCore import Qt, Slot

from ui_superclasses.lookup_window import LookupWindow
from user_interface.account_details_window import AccountDetailsWindow
from user_interface.manage_data import load_data
from user_interface.manage_data import update_data
from bank_account.bank_account import BankAccount

class ClientLookupWindow(LookupWindow):

    def __init__(self):
        """
        Initializes the ClientLookupWindow and loads client and 
        account data.
        """
        super().__init__()
        
        # Load data from CSV files
        self.client_listing, self.accounts = load_data()
        
        # Establish signal-slot connections
        self.lookup_button.clicked.connect(self.__on_lookup_client)
        self.client_number_edit.textChanged.connect(self.__on_text_changed)
        self.account_table.cellClicked.connect(self.__on_select_account)
        self.filter_button.clicked.connect(self.on_filter_clicked) 

    @Slot() 
    def __on_lookup_client(self): 
        """
        Slot for lookup_button clicked signal. Displays client 
        information and associated accounts.
        """
        try:
            client_number = int(self.client_number_edit.text())
        except:
            QMessageBox.information(self, "Input Error", 
                                   "The client number must be a numeric value.") 
            self.reset_display()
            return
        
        # Check if client exists in dictionary
        if client_number not in self.client_listing:
            QMessageBox.information(
                self, "Not Found", 
                f"Client Number: {client_number} not found.")  
            self.reset_display()
            return
        
        # Get the client object
        client = self.client_listing[client_number]
        
        # Display client name
        self.client_info_label.setText(
            f"Client Name: {client.first_name} {client.last_name}")  
        
        # Populate account table
        row = 0
        for account in self.accounts.values():
            if account.client_number == client_number:
                # Add a new row
                self.account_table.insertRow(row)
                
                # Account Number column
                account_num_item = QTableWidgetItem(
                    str(account.account_number))
                account_num_item.setTextAlignment(Qt.AlignCenter)
                self.account_table.setItem(row, 0, account_num_item)
                
                # Balance column
                balance_item = QTableWidgetItem(
                    f"${account.balance:,.2f}")
                balance_item.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
                self.account_table.setItem(row, 1, balance_item) 
                
                # Date Created column
                date_item = QTableWidgetItem(str(account._date_created))
                date_item.setTextAlignment(Qt.AlignCenter)
                self.account_table.setItem(row, 2, date_item)  
                
                # Account Type column
                type_item = QTableWidgetItem(account.__class__.__name__)
                type_item.setTextAlignment(Qt.AlignCenter) 
                self.account_table.setItem(row, 3, type_item)
                
                row += 1
        
        # Resize columns to fit content
        self.account_table.resizeColumnsToContents()

        # Reset filter to show all data when new client is looked up
        self.toggle_filter(False) 

    @Slot()
    def __on_text_changed(self) -> None:
        """
        Slot for client_number_edit textChanged signal.
        Clears all rows from the account_table. 
        """
        self.account_table.setRowCount(0)  
    
    @Slot(int, int)
    def __on_select_account(self, row: int, column: int) -> None:
        """
        Slot for account_table cellClicked signal.
        Opens AccountDetailsWindow for the selected account.
        Args:
            row (int): The row that was clicked.
            column (int): The column that was clicked.
        """
        # Get account number from the first column (column 0) of selected row
        account_number_item = self.account_table.item(row, 0)
        
        # Check if account number is not blank
        if account_number_item is None or account_number_item.text() == "":
            QMessageBox.information(self, "Invalid Selection",
                                "Please select a valid record.")
            return
        
        # Convert account number to int
        account_number = int(account_number_item.text())
        
        # Check if account exists in dictionary
        if account_number in self.accounts:
            # Get the BankAccount object
            account = self.accounts[account_number]
            
            # Create and open AccountDetailsWindow as dialog
            details_window = AccountDetailsWindow(account)

            details_window.balance_updated.connect(self.update_data) 

            details_window.exec_()
        else:
            QMessageBox.information(self, "No Bank Account",
                                "Bank Account selected does not exist.")

    @Slot(BankAccount)
    def update_data(self, account: BankAccount):
        """
        Slot for balance_updated signal.
        Updates the account table and dictionary with new balance.
        
        Args:
            account (BankAccount): The updated bank account.
        """
        # Loop through all rows in the account_table
        for row in range(self.account_table.rowCount()):
            # Get account number from first column
            account_number_item = self.account_table.item(row, 0)
            account_number = int(account_number_item.text())
            
            # Check if this is the account that was updated
            if account_number == account.account_number:
                # Update balance in second column with proper formatting
                balance_item = QTableWidgetItem(f"${account.balance:,.2f}")
                balance_item.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
                self.account_table.setItem(row, 1, balance_item)
                break
        
        # Update the accounts dictionary
        self.accounts[account.account_number] = account
        
        # Update the CSV file
        update_data(account)

    @Slot()
    def on_filter_clicked(self):
        """
        Slot for filter_button clicked signal. Applies or resets filtering
        on the account table based on user-defined criteria.
        """
        if self.filter_button.text() == "Apply Filter":
            # Get the filter criteria
            column_index = self.filter_combo_box.currentIndex()
            search_text = self.filter_edit.text()
            
            # Loop through each row and apply filter
            for i in range(self.account_table.rowCount()):
                # Get the text from the cell in the selected column
                item = self.account_table.item(i, column_index)
                
                # Check if search text is in cell text 
                if item and search_text in item.text():
                    self.account_table.setRowHidden(i, False)  
                else:
                    self.account_table.setRowHidden(i, True)   
            
            # Switch to "Reset"
            self.toggle_filter(True)
        else:
            # Switch back to "Apply Filter" and show all rows
            self.toggle_filter(False)

    def toggle_filter(self, filter_on):
        """
        Toggles the display of filter widgets to indicate whether filtering
        is active.
        
        Args:
            filter_on (bool): True if filtering is active, False if not. 
        """
        # Always enable the filter button
        self.filter_button.setEnabled(True)
        
        if filter_on:
            # Filtering is active
            self.filter_button.setText("Reset")
            self.filter_combo_box.setEnabled(False)
            self.filter_edit.setEnabled(False)
            self.filter_label.setText("Data is Currently Filtered")
        else:
            # No filtering - show all data
            self.filter_button.setText("Apply Filter")
            self.filter_combo_box.setEnabled(True)
            self.filter_edit.setEnabled(True)
            self.filter_edit.setText("")
            self.filter_combo_box.setCurrentIndex(0)
            
            # Show all rows
            for i in range(self.account_table.rowCount()):
                self.account_table.setRowHidden(i, False)
            
            self.filter_label.setText("Data is Not Currently Filtered")    
            

        
