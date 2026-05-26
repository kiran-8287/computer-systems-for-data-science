
import smtplib
from email.mime.text import MIMEText

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

SENDER_EMAIL = "your_email@gmail.com"
PASSWORD = "your_app_password"
RECEIVER_EMAIL = "receiver@example.com"


def main():
    subject = "Test Email"
    body = "Hello, this is a test email from Python."

    # TODO: Create MIMEText object
    msg = MIMEText(body)

    # TODO: Set headers (From, To, Subject)
    msg['From'] = SENDER_EMAIL
    msg['To'] = RECEIVER_EMAIL
    msg['Subject'] = subject

    try:
        # TODO: Create SMTP session
        server = smtplib.SMTP(SMTP_SERVER,SMTP_PORT)

        # TODO: Start TLS encryption
        server.starttls()

        # TODO: Login with credentials
        server.login(SENDER_EMAIL,PASSWORD)

        # TODO: Send email using correct method
        server.sendmail(SENDER_EMAIL,RECEIVER_EMAIL,msg.as_string())

        print("Email sent successfully!")

    except Exception as e:
        print("Error:", e)

    finally:
        # TODO: Close SMTP connection
        server.quit()


if __name__ == "__main__":
    main()