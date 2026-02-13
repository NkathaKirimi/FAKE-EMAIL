import smtplib
from email.message import EmailMessage

# Updated credentials and recipient
my_gmail = "universityzetech97@gmail.com"
my_app_pass = "gdlcwkthbwmmacpg"
recipient = "fredrick.ochieng@zetech.ac.ke"

msg = EmailMessage()
# Header as requested
msg['From'] = 'Do not reply to this email (via Zetech Digital School) <admin@zetech.ac.ke>'
msg['To'] = recipient
msg['Subject'] = "New sign in to your Zetech Digital School account"

# Updated body to address Fredrick Ochieng
msg.set_content("""
<html>
<body>
    <p>Hello Fredrick Ochieng,</p>
    <p>Your Zetech Digital School account was just signed in  from a new device.</p>
    <ul>
        <li><b>Your account:</b> fredrick.ochieng@zetech.ac.ke</li>
        <li><b>Date:</b> Friday, 13 February 2026, 10:56 AM</li>
        <li><b>Device:</b> Mozilla/5.0 (Linux; Android 10; K) Chrome/144.0.0.0</li>
        <li><b>IP:</b> 105.161.192.45</li>
    </ul>
    <p>If this was you, then you don't need to do anything.</p>
    <p>If you don't recognise this activity, please change your password.</p>
</body>
</html>
""", subtype='html')

try:
    print(f"🔄 Sending email to {recipient}...")
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(my_gmail, my_app_pass)
        server.send_message(msg)
    print("✅ SENT SUCCESSFULLY!")
except Exception as e:
    print(f"❌ Error: {e}")