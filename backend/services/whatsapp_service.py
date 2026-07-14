from sqlalchemy.orm import Session

from schemas.whatsapp import WhatsAppEvent
from services.pipeline_service import PipelineService
from telephony.whatsapp_provider import WhatsAppProvider
from utils.file_manager import FileManager
from utils.whatsapp_formatter import WhatsAppFormatter


class WhatsAppService:
    """
    Service layer for processing incoming WhatsApp messages.
    """

    @staticmethod
    async def process_message(
        db: Session,
        event: WhatsAppEvent,
    ):
        """
        Process an incoming WhatsApp event.
        """

        provider = WhatsAppProvider()

        # -------------------------
        # TEXT MESSAGE
        # -------------------------
        if event.message_type == "text":

            pipeline_result = await PipelineService.process_text(
                db=db,
                text=event.text,
                source="whatsapp",
                sender_number=event.sender_number,
            )

            summary = WhatsAppFormatter.format_pipeline_result(
                pipeline_result
            )

            await provider.send_text_message(
                to=event.sender_number,
                message=summary,
            )

            return pipeline_result

        # -------------------------
        # AUDIO MESSAGE
        # -------------------------
        if event.message_type == "audio":

            if not event.media_id:
                raise ValueError(
                    "Audio message does not contain a media ID."
                )

            audio_bytes = await provider.download_media(
                event.media_id
            )

            extension = (
                event.mime_type.split("/")[-1]
                if event.mime_type
                else "ogg"
            )

            temp_file = FileManager.create_temp_file(
                extension
            )

            try:

                with open(temp_file, "wb") as file:
                    file.write(audio_bytes)

                pipeline_result = await PipelineService.process_audio(
                    db=db,
                    audio_path=str(temp_file),
                    source="whatsapp",
                    sender_number=event.sender_number,
                )

                summary = WhatsAppFormatter.format_pipeline_result(
                    pipeline_result
                )

                await provider.send_text_message(
                    to=event.sender_number,
                    message=summary,
                )

                return pipeline_result

            except Exception:

                await provider.send_text_message(
                    to=event.sender_number,
                    message=(
                        "❌ VoiceLedger AI\n\n"
                        "We couldn't process your request."
                        "\nPlease try again."
                    ),
                )

                raise

            finally:

                FileManager.delete_file(
                    temp_file
                )

        # -------------------------
        # UNSUPPORTED MESSAGE
        # -------------------------
        await provider.send_text_message(
            to=event.sender_number,
            message=(
                "⚠️ VoiceLedger AI\n\n"
                "Currently, only text and voice messages are supported."
            ),
        )

        return {
            "success": False,
            "type": event.message_type,
            "message": "Unsupported message type.",
        }