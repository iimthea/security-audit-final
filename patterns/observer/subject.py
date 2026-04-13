"""
Description: A class for Subject.
"""
__author__ = "Thea Cabacungan"
__version__ = "1.0.0"

from patterns.observer.observer import Observer

class Subject:
    """
    Subject class: maintains a list of observers and notifies them of 
    state changes. 
    """
    
    def __init__(self):
        """
        Initializes class attributes.
        """
        self.__observers = []
    
    def attach(self, observer: Observer) -> None:
        """
        Attach an observer to the subject.
        
        Args:
            observer (Observer): The observer to attach.
        """
        self.__observers.append(observer)
    
    def detach(self, observer: Observer) -> None:
        """
        Detach an observer from the subject.
        
        Args:
            observer (Observer): The observer to detach.
        """
        self.__observers.remove(observer)
    
    def notify(self, message: str) -> None:
        """
        Notify all attached observers of a state change.
        
        Args:
            message (str): The notification message to send to observers.
        """
        for observer in self.__observers:
            observer.update(message)   
