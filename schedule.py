import yagmail
from datetime import datetime, timedelta
import os
from dotenv import load_dotenv

load_dotenv()

EMAIL_ID = os.getenv("EMAIL_ID")
EMAIL_PASS = os.getenv("EMAIL_PASS")

def send_email(email, msg, dept):
    sender = EMAIL_ID
    password = EMAIL_PASS 
    receiver = email

    yag = yagmail.SMTP(sender, password)
    yag.send(
        to=receiver,
        subject=f"Shift Man power of {dept}",
        contents=msg
    )
