import os
import pickle
import subprocess


@staticmethod
def simulate_send_email(email_address, subject, message):
        """
        Sends a 'simulated' email in the form of adding an email message 
        to a text file.  The message will appear in the 'observer_emails.txt' 
        file within the 'output' directory of the current project directory.
        
        Args:
            email_address (str):  The email address to which the 'simulated' message is sent.
            subject (str):  The subject line for the 'simulated' message.
            message (str): The message body for the 'simulated' message.
        """
        directory = "output"
        filename = "observer_emails.txt"
        path = os.path.join(directory, filename)
        os.makedirs(directory, exist_ok=True)
        with open(path, "a") as file:
            file.write(f"---\nTo: {email_address}\nSubject: {subject}\nMessage: {message}\n---\n")


# A08:2021 - Software and Data Integrity Failures (Insecure Deserialization)
# Bandit: B301 - pickle.load on untrusted data executes arbitrary code on load
def restore_accounts(backup_file: str):
    """Restore account objects from a binary backup file."""
    with open(backup_file, "rb") as f:
        return pickle.load(f)


# A09:2021 - Security Logging and Monitoring Failures (Command Injection via Logging)
# Bandit: B602 - shell=True with unsanitised input allows OS command injection
def export_log(log_path: str) -> None:
    """Export the application log to a timestamped archive."""
    subprocess.call("zip logs/archive.zip " + log_path, shell=True)