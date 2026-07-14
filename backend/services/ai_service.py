import json

from groq import Groq

from config import settings
from config.logging import logger
from prompts.business_prompt import SYSTEM_PROMPT
from schemas.ai_schema import AIResponse


class AIService:

    client = Groq(
        api_key=settings.groq_api_key,
    )

    @classmethod
    async def process_transcript(
        cls,
        transcript: str,
    ) -> AIResponse:

        logger.info("Sending transcript to LLM.")

        response = cls.client.chat.completions.create(
            model=settings.llm_model,
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT,
                },
                {
                    "role": "user",
                    "content": transcript,
                },
            ],
            temperature=0,
            response_format={"type": "json_object"},
        )

        content = response.choices[0].message.content

        logger.info("Received response from LLM.")

        data = json.loads(content)

        return AIResponse.model_validate(data)