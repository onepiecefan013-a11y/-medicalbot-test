from dotenv import load_dotenv
import os
import smtplib
from email.mime.text import MIMEText
from datetime import datetime

# Load the .env file
load_dotenv()

class EmailAlerts:
    def __init__(self):
        self.emergency_contacts = ["rrkamal626@gmail.com"]
        print("📧 Email alert system initialized")

    def send_alert(self, reason, patient_data=None):
        try:
            sender = os.environ.get("EMAIL_USER")
            password = os.environ.get("EMAIL_PASS")

            if not sender or not password:
                raise ValueError("Missing EMAIL_USER or EMAIL_PASS environment variables")

            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            message_body = f"""🚨 EMERGENCY ALERT 🚨

Reason: {reason}
Time: {timestamp}

Patient Data: {patient_data}

Immediate attention required!
"""
            msg = MIMEText(message_body)
            msg['Subject'] = "Patient Emergency Alert"
            msg['From'] = sender
            msg['To'] = ", ".join(self.emergency_contacts)

            server = smtplib.SMTP("smtp.gmail.com", 587)
            server.starttls()
            server.login(sender, password)
            server.send_message(msg)
            server.quit()

            print(f"✅ Email alert sent to {self.emergency_contacts}")
            return True
        except Exception as e:
            print(f"❌ Email alert failed: {e}")
            return False

email_alerts = EmailAlerts()
