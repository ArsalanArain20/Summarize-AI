from pydantic import BaseModel, Field
from typing import Optional, Literal, List
from datetime import date

class Sentiment(BaseModel):
    sentiment: Literal["positive", "negative", "neutral"] = Field(description="Return sentiment of the text either negative, positive or neutral")

class AdditionalData(BaseModel):
    word: int = Field(..., description='Count of words in the text')  # Field(...) means required
    tokens: int = Field(..., description='Count of tokens in the text')
    tone: str = Field(..., description='Give the tone of the text')
    sentiment: Sentiment
    keywords: List[str] = Field(..., description='Extract important keywords from the text')
    mentiondate: Optional[date] = Field(None, description='Date when the text was mentioned')



    