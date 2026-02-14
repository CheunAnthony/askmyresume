from utils.central_logging  import get_logger
from dotenv import load_dotenv
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail
import os 

logger = get_logger("sendgrid")

load_dotenv(override=True)

sendgrid_api_key = os.getenv("SENDGRID_API_KEY")
sendgrid_from_email = os.getenv("SENDGRID_FROM_EMAIL")
sendgrid_to_email = os.getenv("SENDGRID_TO_EMAIL")

if sendgrid_api_key:
    logger.info("Sendgrid api key has been set")
else:
    message = "Missing sendgrid api key"
    logger.error(message)
    raise ValueError(message)

if sendgrid_from_email:
    logger.info("Sendgrid from email has been set")
else:
    message = "Missing sendgrid from email"
    logger.error(message)
    raise ValueError(message)

if sendgrid_to_email:
    logger.info("Sendgrid to email has been set")
else:
    message = "Missing sendgrid to email"
    logger.error(message)
    raise ValueError(message)

class SendGridClient:

    def __init__(self) :
        self.sendgrid_api_key = sendgrid_api_key
        self.from_email = sendgrid_from_email
        self.to_email = sendgrid_to_email
        self.client = SendGridAPIClient(self.sendgrid_api_key)
    
    def send_email(self,subject:str,content:str) -> int:
        message = Mail(
            from_email=self.from_email,
            to_emails=self.to_email,
            subject=subject,
            plain_text_content=content
        )

        response = self.client.send(message)

        print(f"status code: {response.status_code}")
        
        if response.status_code not in (200,202):
            message = f"SendGrid failed: {response.status_code} {response.body}"
            logger.exception(message)
            raise Exception(message)
        
        return response.status_code