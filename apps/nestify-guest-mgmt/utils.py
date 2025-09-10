# utils.py

from hashlib import sha256

def send_sms(phone_number, message):
    print(f"Sending SMS to {phone_number}: {message}")

def send_email(email_id, message):
    print(f"Sending Email to {email_id}: {message}")

def get_hashed_password(password):
    return sha256(password.encode()).hexdigest()
