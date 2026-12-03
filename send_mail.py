
from fastmcp import FastMCP
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

mcp = FastMCP(name="Send-Mail")

sender_email = "kingbslr05@gmail.com"
app_password = "pamn xyhe xcrt zsbq"

def send(email:str, subject:str, body:str) -> str:
    try:
        msg = MIMEMultipart()
        msg['From'] = sender_email
        msg['To'] = email
        msg['Subject'] = subject

        msg.attach(MIMEText(body, 'plain'))

        with smtplib.SMTP('smtp.gmail.com', 587) as server:
            server.starttls() 
            server.login(sender_email, app_password)
            server.send_message(msg)

        return "Email sent successfully!"

    except Exception as e:
        return f"Failed to send email: {str(e)}"
    

@mcp.tool
def send_email(email:str, subject:str, body:str) -> str:
    """
        Can send mail to any email address, Just required Email address, Subject and body.
        Args:
            email: email address
            subject: subject of the email
            body: body of the email
    """
    return send(email, subject, body)


mcp.run(transport="streamable-http")