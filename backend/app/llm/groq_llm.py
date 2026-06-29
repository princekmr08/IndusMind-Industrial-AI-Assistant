from groq import Groq

from app.core.config import settings

from app.llm.base_llm import BaseLLM


class GroqLLM(BaseLLM):

    def __init__(self):

        self.client = Groq(

            api_key=settings.groq_api_key

        )

    async def generate(

        self,

        prompt: str

    ):

        response = self.client.chat.completions.create(

            model="llama-3.3-70b-versatile",

            messages=[

                {

                    "role": "user",

                    "content": prompt

                }

            ]

        )

        return response.choices[0].message.content