from dotenv import load_dotenv
from utils.central_logging import get_logger
import os
import requests


logger =  get_logger("pushover")
load_dotenv(override=True)


pushover_api_token = os.getenv("PUSHOVER_API_TOKEN")
pushover_user_key = os.getenv("PUSHOVER_USER_KEY")

if pushover_api_token:
    logger.info("Pushover api token has been set")
else:
    message = "Error pushover api token has been set"
    logger.error(message)
    raise ValueError(message)

if pushover_user_key:
    logger.info("Pushover user key has been set")
else:
    message = "Error pushover user key has been set"
    logger.error(message)
    raise ValueError(message)


class PushoverClient:

    def __init__(self):

        self.api_token = pushover_api_token
        self.user_key = pushover_user_key
    

    def send(self,title:str,message:str,priority:int=1) -> dict:
        url = "https://api.pushover.net/1/messages.json"

        payload = {
            "token": self.api_token,
            "user": self.user_key,
            "title": title,
            "message": message,
            "priority": priority
        }

        response = requests.post(url,data=payload)

        if response.status_code != 200:
            message = f"Pushover error: {response.status_code} - {response.text}"
            logger.exception(message)
            raise Exception(message)
        
        return response.json()
        