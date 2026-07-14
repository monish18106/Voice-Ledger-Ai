from sarvamai import SarvamAI

from config import settings
from schemas.transcript import Transcript


class SarvamService:

    client = SarvamAI(
        api_subscription_key=settings.sarvam_api_key,
    )

    @classmethod
    async def transcribe_audio(cls, audio_path: str) -> Transcript:

        with open(audio_path, "rb") as audio_file:

            response = cls.client.speech_to_text.transcribe(
                file=audio_file,
                model="saaras:v3",
                language_code="en-IN",
                mode="transcribe"
            )

        return Transcript(
            text=response.transcript,
            language=getattr(response, "language_code", "en-IN"),
            duration=None,
        )