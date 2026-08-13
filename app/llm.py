from typing import Optional, Type

from langchain_groq import ChatGroq
from pydantic import BaseModel

from app.config import (
    GROQ_API_KEY,
    GROQ_MODEL,
    TEMPERATURE,
)


class LLM:

    def __init__(self):

        self.model = ChatGroq(
            api_key=GROQ_API_KEY,
            model=GROQ_MODEL,
            temperature=TEMPERATURE,
        )

    def invoke(
        self,
        system_prompt: str,
        user_prompt: str,
        output_schema: Optional[Type[BaseModel]] = None,
    ):

        messages = [
            ("system", system_prompt),
            ("human", user_prompt),
        ]

        if output_schema is None:

            response = self.model.invoke(messages)

            return response.content.strip()

        structured_llm = self.model.with_structured_output(
            output_schema
        )

        return structured_llm.invoke(messages)


llm = LLM()