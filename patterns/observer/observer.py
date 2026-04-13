"""
Description: A class for Observer.
"""
__author__ = "Thea Cabacungan"
__version__ = "1.0.0"

from abc import ABC, abstractmethod

class Observer(ABC):
    """
    Abstract class for observers in Observer Pattern. 
    """
    
    @abstractmethod
    def update(self, message: str) -> None:
        """
        Update method notify observers when there are changes in the subject.
        
        Args:
            message (str): The notification message from the subject. 
        """
        pass  