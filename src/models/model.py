import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from langchain_openai import ChatOpenAI
from src.config import settings

class Models_Class:
    def __init__(self):
        self.key = settings.OPENAI_API_KEY
        # Instantiate the model ONCE and store as attribute
        self.summarize_model = ChatOpenAI(
            api_key=self.key,
            model="gpt-3.5-turbo",
            temperature=0.3,
            max_tokens=250
        )

        self.features_model = ChatOpenAI(
            api_key=self.key,
            model="gpt-4o-mini",
            temperature=0.2
        )

    # Optionally, provide a method to get the model object
    def get_summarize_model(self):
        return self.summarize_model
    
    def get_features_model(self):
        return self.features_model
    