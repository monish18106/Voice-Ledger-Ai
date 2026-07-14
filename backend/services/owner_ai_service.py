import json
from pathlib import Path

from groq import Groq

from config import settings
from config.logging import logger
from schemas.owner_query import OwnerQuery
from schemas.query_intent import QueryIntent


class OwnerAIService:

    client = Groq(
        api_key=settings.groq_api_key,
    )

    prompt = (
        Path("prompts/query_prompt.txt")
        .read_text(encoding="utf-8")
    )

    @classmethod
    async def process_question(
        cls,
        query: OwnerQuery,
    ) -> QueryIntent:

        logger.info(
            "Sending owner query to Groq."
        )

        response = cls.client.chat.completions.create(
            model=settings.llm_model,
            temperature=0,
            response_format={
                "type": "json_object"
            },
            messages=[
                {
                    "role": "system",
                    "content": cls.prompt,
                },
                {
                    "role": "user",
                    "content": query.question,
                },
            ],
        )

        result = json.loads(
            response.choices[0].message.content
        )

        logger.info(
            "Owner query classified successfully."
        )

        return QueryIntent(**result)