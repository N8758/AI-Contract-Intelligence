import os
import smtplib

from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

from dotenv import load_dotenv


load_dotenv()


class NotificationService:

    def __init__(self):

        self.smtp_server = os.getenv("SMTP_SERVER")

        self.smtp_port = int(

            os.getenv(

                "SMTP_PORT",

                587,

            )

        )

        self.username = os.getenv("SMTP_USERNAME")

        self.password = os.getenv("SMTP_PASSWORD")

        self.sender = os.getenv("SMTP_SENDER")

    def send_email(

        self,

        recipient,

        subject,

        body,

    ):

        try:

            message = MIMEMultipart()

            message["From"] = self.sender

            message["To"] = recipient

            message["Subject"] = subject

            message.attach(

                MIMEText(

                    body,

                    "plain",

                )

            )

            server = smtplib.SMTP(

                self.smtp_server,

                self.smtp_port,

            )

            server.starttls()

            server.login(

                self.username,

                self.password,

            )

            server.sendmail(

                self.sender,

                recipient,

                message.as_string(),

            )

            server.quit()

            return {

                "success": True,

                "message": "Email sent successfully."

            }

        except Exception as e:

            return {

                "success": False,

                "error": str(e),

            }
        
    def send_contract_approved(

        self,

        recipient,

        contract_number,

    ):

        subject = f"Contract {contract_number} Approved"

        body = f"""
Hello,

Your contract has been approved successfully.

Contract Number:
{contract_number}

Status:
APPROVED

Regards,
AI Enterprise Contract Intelligence Platform
"""

        return self.send_email(

            recipient,

            subject,

            body,

        )


    def send_contract_rejected(

        self,

        recipient,

        contract_number,

        reason,

    ):

        subject = f"Contract {contract_number} Rejected"

        body = f"""
Hello,

Your contract has been rejected.

Contract Number:
{contract_number}

Reason:
{reason}

Regards,
AI Enterprise Contract Intelligence Platform
"""

        return self.send_email(

            recipient,

            subject,

            body,

        )


    def send_review_request(

        self,

        recipient,

        contract_number,

    ):

        subject = f"Contract {contract_number} Requires Review"

        body = f"""
Hello,

A new contract requires your review.

Contract Number:
{contract_number}

Please login to the platform and review it.

Regards,
AI Enterprise Contract Intelligence Platform
"""

        return self.send_email(

            recipient,

            subject,

            body,

        )


    def send_exception_alert(

        self,

        recipient,

        contract_number,

        error,

    ):

        subject = f"Exception Raised - {contract_number}"

        body = f"""
Hello,

An exception occurred while processing a contract.

Contract Number:
{contract_number}

Error:
{error}

Immediate attention is required.

Regards,
AI Enterprise Contract Intelligence Platform
"""

        return self.send_email(

            recipient,

            subject,

            body,

        )
    def health(

        self,

    ):

        try:

            if not self.smtp_server:

                return {

                    "success": False,

                    "message": "SMTP_SERVER is not configured."

                }

            if not self.username:

                return {

                    "success": False,

                    "message": "SMTP_USERNAME is not configured."

                }

            if not self.password:

                return {

                    "success": False,

                    "message": "SMTP_PASSWORD is not configured."

                }

            server = smtplib.SMTP(

                self.smtp_server,

                self.smtp_port,

                timeout=10,

            )

            server.starttls()

            server.login(

                self.username,

                self.password,

            )

            server.quit()

            return {

                "success": True,

                "message": "SMTP connection successful."

            }

        except Exception as e:

            return {

                "success": False,

                "error": str(e),

            }


if __name__ == "__main__":

    notification = NotificationService()

    print("=" * 60)

    print("NOTIFICATION SERVICE TEST")

    print("=" * 60)

    health = notification.health()

    print(health)

    # Uncomment after configuring SMTP credentials in .env

    # result = notification.send_email(
    #     recipient="your_email@example.com",
    #     subject="Test Email",
    #     body="This is a test email from AI Enterprise Contract Intelligence Platform."
    # )
    # print(result)