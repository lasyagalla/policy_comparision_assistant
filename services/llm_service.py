import os
from dotenv import load_dotenv
import os
from azure.ai.inference import ChatCompletionsClient
from azure.ai.inference.models import (
    SystemMessage,
    UserMessage
)
from azure.core.credentials import AzureKeyCredential
load_dotenv()

class LLMService:

    def __init__(self):
        token = os.getenv("GITHUB_TOKEN")
        self.client = ChatCompletionsClient(
            endpoint="https://models.github.ai/inference",
            credential=AzureKeyCredential(token),
        )
        

        self.model = "openai/gpt-4.1"

    def generate_response(
            self,
            system_prompt,
            user_prompt
    ):

        response = self.client.complete(
            model=self.model,
            messages=[
                SystemMessage(system_prompt),
                UserMessage(user_prompt)
            ]
        )

        return response.choices[0].message.content