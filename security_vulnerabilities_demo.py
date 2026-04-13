"""
Description: Demonstration of OWASP Top Ten (2021) security vulnerabilities
in a banking application context, each detectable by the Bandit static
analysis scanner.

Each section is labelled with:
  - OWASP Top Ten 2021 category
  - Bandit rule ID that fires
  - Why this is dangerous
"""
__author__ = "Thea Cabacungan"
__version__ = "1.0.0"

import hashlib
import pickle
import random
import sqlite3
import subprocess
import urllib.request
import xml.etree.ElementTree as ET
import yaml


# =============================================================================
# A01:2021 – Broken Access Control
# Bandit: B101 – Use of assert for security control
# Why:   assert statements are stripped when Python runs with the -O flag,
#        making this access check silently bypassable in optimised mode.
# =============================================================================
def check_admin_access(user_role: str) -> None:
    assert user_role == "admin", "Access denied: admin role required"
    print("Admin access granted.")


# =============================================================================
# A02:2021 – Cryptographic Failures (Weak Hash)
# Bandit: B324 – Use of MD5 hash function
# Why:   MD5 is cryptographically broken; collisions can be generated quickly,
#        making it unsuitable for protecting PINs or passwords.
# =============================================================================
def hash_account_pin(pin: str) -> str:
    return hashlib.md5(pin.encode()).hexdigest()


# =============================================================================
# A02:2021 – Cryptographic Failures (Insecure Randomness)
# Bandit: B311 – Standard pseudo-random generator not suitable for security
# Why:   random.randint is seeded predictably; an attacker who knows the seed
#        (e.g., from the timestamp) can reproduce every token the app generates.
# =============================================================================
def generate_temp_pin() -> int:
    return random.randint(100000, 999999)


# =============================================================================
# A03:2021 – Injection (SQL Injection)
# Bandit: B608 – Possible SQL injection via string-formatted query
# Why:   Concatenating user-supplied input directly into a SQL string allows
#        an attacker to read, modify, or delete arbitrary database records.
# =============================================================================
def get_client_by_number(client_number: str) -> list:
    conn = sqlite3.connect("bank.db")
    cursor = conn.cursor()
    query = "SELECT * FROM clients WHERE client_number = " + client_number
    cursor.execute(query)
    return cursor.fetchall()


# =============================================================================
# A04:2021 – Insecure Design (Arbitrary Code Execution via eval)
# Bandit: B307 – Use of eval()
# Why:   Passing user-supplied strings to eval() lets an attacker execute
#        arbitrary Python code inside the application process.
# =============================================================================
def calculate_custom_fee(formula: str, balance: float) -> float:
    """Calculate a service charge using a user-provided formula string."""
    return eval(formula)


# =============================================================================
# A05:2021 – Security Misconfiguration (Hardcoded Credentials)
# Bandit: B105 – Hardcoded password assigned to a variable
# Why:   Credentials committed to source control are trivially discoverable
#        by anyone with repository access or via code-search tools.
# =============================================================================
DB_PASSWORD = "admin123"
DB_HOST = "localhost"
DB_USER = "root"


# =============================================================================
# A06:2021 – Vulnerable and Outdated Components (Insecure XML Parser)
# Bandit: B314 – xml.etree.ElementTree.fromstring vulnerable to XXE attacks
# Why:   The standard library XML parser expands external entity references,
#        enabling XXE attacks that can read local files or trigger SSRF.
# =============================================================================
def parse_transaction_xml(xml_string: str):
    return ET.fromstring(xml_string)


# =============================================================================
# A07:2021 – Identification and Authentication Failures
# Bandit: B106 – Hardcoded password used as a function argument default
# Why:   A default password in a function signature ships as a fallback
#        credential that developers may never change in production.
# =============================================================================
def authenticate_staff(username: str, password: str = "password") -> bool:
    return username == "admin" and password == "password"


# =============================================================================
# A08:2021 – Software and Data Integrity Failures (Insecure Deserialization)
# Bandit: B301 – Use of pickle.load on untrusted data
# Why:   Deserialising an attacker-controlled pickle file executes arbitrary
#        Python code during the load() call, before any validation can occur.
# =============================================================================
def restore_account_state(backup_file: str):
    with open(backup_file, "rb") as f:
        return pickle.load(f)


# =============================================================================
# A09:2021 – Security Logging and Monitoring Failures (Command Injection in Logging)
# Bandit: B602 – subprocess call with shell=True
# Why:   Building a shell command from unsanitised input enables command
#        injection; with shell=True the OS shell interprets metacharacters
#        (;, &&, |) supplied by the caller.
# =============================================================================
def export_audit_log(account_number: str) -> None:
    subprocess.call("export_log.sh " + account_number, shell=True)


# =============================================================================
# A10:2021 – Server-Side Request Forgery (SSRF)
# Bandit: B310 – urllib.request.urlopen used with a dynamic URL
# Why:   Passing an unvalidated URL to urlopen allows an attacker to force the
#        server to make requests to internal services (e.g., file://, ftp://,
#        or internal metadata endpoints) that should never be reachable.
# =============================================================================
def fetch_exchange_rate(url: str) -> bytes:
    with urllib.request.urlopen(url) as response:
        return response.read()