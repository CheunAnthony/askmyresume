from utils.central_logging import get_logger
from openai import OpenAI
from dotenv import load_dotenv
import os

logger = get_logger("embedding")

load_dotenv(override=True)

openai_api_key = os.getenv("OPENAI_API_KEY")

if openai_api_key:
    logger.info("Openai api key has been set")
else:
    logger.error("Openai api key has not been found")



class OpenaiEmbedder:

    def __init__(self, model: str = "text-embedding-3-small") :
        self.client =  OpenAI(api_key=openai_api_key)
        self.model = model

    def embed_text(self,text:str) -> list[float]:

        if not text:
            message = "Can not be an empty text"
            logger.error(message)
            raise ValueError(message)

        response = self.client.embeddings.create(
            model=self.model,
            input=text        
            )
        
        return response.data[0].embedding
    

    def embed_multiple_texts(self,texts:list[str]) -> list[list[float]]:

        if not texts:
            message = "Can not be an empty list of texts"
            logger.error(message)
            raise ValueError(message)
        
        response = self.client.embeddings.create(
            model= self.model,
            input= texts
        )

        return [item.embedding for item in response.data]