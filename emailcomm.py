import pandas as pd
import smtplib, ssl
from getpass import getpass
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Step 1: Given lists
ListA = [1, 2, 3, 4, 3]
ListB = [4, 5, 3, 1, 5]

# Step 2: Function to find common elements
def common_elements(ListA, ListB):
    Output = []
    for i in ListA:
        if i in ListB:
            Output.append(i)
    print("Common elements:", Output)
    return Output

C = common_elements(ListA, ListB)

# Step 3: Create dictionary (single-row format)
data = {
    "Element A": [ListA],
    "Element B": [ListB],
    "Common Elements": [C]
}

# Step 4: Convert to DataFrame (one row)
df = pd.DataFrame(data)
print("\nDataFrame:\n", df)

# Step 5: Convert DataFrame → HTML
html = df.to_html(index=False, border=1, justify="center")

# Step 6: Email configuration
Gopinath = "gopiniyan310323@gmail.com"
recipient = "rjraman100@gmail.com"
subject = "Common Elements Table - Mail Sent From PyCharm"
smtp_server = "smtp.gmail.com"
port = 465
username = Gopinath
password = getpass("Enter your Gmail App Password: ")

# Step 7: Create email
msg = MIMEMultipart("alternative")
msg["Subject"] = "Common Elements Table - Mail Sent From PyCharm"
msg["From"] = "<gopiniyan310323@gmail.com>"
msg["To"] = "rjraman100@gmail.com"

html_body = f"""
<html>
  <body>
    <h2>Common Elements Between Two Lists</h2>
    {html}
  </body>
</html>
"""
msg.attach(MIMEText(html_body, "html"))

# Step 8: Send email
context = ssl.create_default_context()
try:
    with smtplib.SMTP_SSL(smtp_server, port, context=context) as server:
        server.login(username, password)
        server.sendmail(Gopinath, recipient, msg.as_string())
    print("✅ Email sent successfully — table format with one row only!")
except Exception as e:
    print("❌ Error sending email:", e)