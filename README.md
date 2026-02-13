#Fake-Email-Project
The email should be sent to fredrick.ochieng@zetech.ac.ke
Windows Email Spoofing Setup- Copy-Paste Guide
Install Python (2 minutes)
Go to python.org/downloads. Download Python 3.12 (latest). During installation, check "Add Python
to PATH". Click Install Now.
Verify Python Works
Press Win+R, type cmd, press Enter. Run: python--version. Should show Python 3.12.x. Run: pip--
version. Should show pip version.
Create Project Folder
In Command Prompt, run: mkdir C:\EmailSpoof. Then: cd C:\EmailSpoof.
Create Python File
In same Command Prompt, run: notepad spoof.py. Notepad opens. Press Ctrl+A to select all, Delete
everything.
Copy paste this entire code to notepad:
import smtplib
from email.message import EmailMessage
#Updated credentials
my_gmail = "universityzetech97@gmail.com"
my_app_pass = "tcofzhubgpzssqye"
recipient = "kirimimercy@zetech.ac.ke"
msg = EmailMessage()
#Updated header as requested
msg['From'] = 'Do not reply to this email (via Zetech Digital School) <admin@zetech.ac.ke>'
msg['To'] = recipient
msg['Subject'] = "New sign in to your Zetech Digital School account"
msg.set_content("""
<html>
<body>
<p>Hi BSCIT-05-0047/2024Mercy Kirimi</p>
<p>Your Zetech Digital School account was just signed in to from a new device.</p>
<ul>
<li><b>Your account:</b> bscit-05-0047/2024kirimimercy @zetech.ac.ke</li>
<li><b>Date:</b> Friday, 6 February 2026, 1:42 PM</li>
<li><b>Device:</b> Mozilla/5.0 (Linux; Android 10; K) Chrome/144.0.0.0</li>
<li><b>IP:</b> 105.161.192.45</li>
</ul>
<p>If this was you, then you don't need to do anything.</p>
<p>If you don't recognise this activity, please change your password.</p>
</body>
</html>
""", subtype='html')
try:
print("
🔄
Sending email...")
with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
server.login(my_gmail, my_app_pass)
server.send_message(msg)
print("
✅
SENT SUCCESSFULLY!")
except Exception as e:
print(f"
❌
Error: {e}")
Generate Gmail App Password (MANDATORY)
Go to myaccount.google.com → Security → search "App passwords" → App name: "Spoof Test" →
Generate → Copy 16 characters (no spaces). Paste into line 6: my_app_pass = "abcd efgh ijkl mnop".
Save File
Press Ctrl+S. Click Yes if prompted. Close Notepad.
Run the Spoof
In Command Prompt (still in C:\EmailSpoof): python spoof.py. Watch for " SUCCESS!".
