__author__ = "ACE Faculty"
__version__ = "1.0.0"
__credits__ = ""

from ui_superclasses.details_window import DetailsWindow
from PySide6.QtWidgets import QMessageBox
from PySide6.QtCore import Signal, Slot 
from bank_account.bank_account import BankAccount
import copy

class AccountDetailsWindow(DetailsWindow):
    """
    A class used to display account details and perform bank account transactions.
    """

    balance_updated = Signal(BankAccount) 
    
    def __init__(self, account: BankAccount) -> None:
        """
        Initializes a new instance of the ExtendedAccountDetails window.
        Args:
            account: The bank account to be displayed.
        Returns:
            None
        """
        super().__init__()

        # Check if account is an instance of BankAccount
        if isinstance(account, BankAccount):
            # Store a copy of the account
            self.__account = copy.deepcopy(account)
            
            # Display account number and balance
            self.account_number_label.setText(str(self.__account.account_number))
            self.balance_label.setText(f"${self.__account.balance:,.2f}")
            
            # Establish signal-slot connections
            self.deposit_button.clicked.connect(self.__on_apply_transaction) 
            self.withdraw_button.clicked.connect(self.__on_apply_transaction)
            self.exit_button.clicked.connect(self.__on_exit)
        else:
            # Close window if account is not valid
            self.reject()  

    @Slot()
    def __on_apply_transaction(self):
        """
        Slot for deposit_button and withdraw_button clicked signals.
        """
        # Validate transaction amount
        try:
            amount = float(self.transaction_amount_edit.text())
        except:
            QMessageBox.information(self, "Invalid Data",
                                "Amount must be numeric.")
            self.transaction_amount_edit.setFocus()
            return
        
        # Process transaction
        try:
            # Determine which button was clicked
            if self.sender() == self.deposit_button:
                transaction_type = "Deposit"
                self.__account.deposit(amount)
            elif self.sender() == self.withdraw_button:
                transaction_type = "Withdraw"
                self.__account.withdraw(amount)
            
            # Update balance label with new balance
            self.balance_label.setText(f"${self.__account.balance:,.2f}")
            
            # Emit signal with updated account
            self.balance_updated.emit(self.__account)  
        
            # Clear transaction amount and set focus
            self.transaction_amount_edit.setText("")
            self.transaction_amount_edit.setFocus() 
            
        except Exception as e:
            QMessageBox.information(self, f"{transaction_type} Failed",
                                str(e))
            self.transaction_amount_edit.setText("")
            self.transaction_amount_edit.setFocus()  
    
    @Slot()
    def __on_exit(self):
        """
        Slot for exit_button clicked signal.
        Closes the dialog window.
        """
        self.close()    
