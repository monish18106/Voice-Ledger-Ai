from sqlalchemy.orm import Session

from config.logging import logger

from models.enums import (
    CommunicationSource,
    AIProcessingStatus,
)

from services.ai_service import AIService
from services.business_engine import BusinessEngine
from services.communication_service import CommunicationService
from services.sarvam_service import SarvamService


class PipelineService:

    @classmethod
    async def process_audio(
        cls,
        db: Session,
        audio_path: str,
        source: str = "upload",
        sender_number: str | None = None,
    ):

        logger.info("Starting AI audio pipeline.")

        # ----------------------------------
        # Step 1: Speech To Text
        # ----------------------------------

        transcript = await SarvamService.transcribe_audio(
            audio_path
        )

        logger.info(
            f"Transcript: {transcript.text}"
        )

        # ----------------------------------
        # Step 2: Save Communication
        # ----------------------------------

        communication = await CommunicationService.create_entry(

            db=db,

            source=CommunicationSource.AUDIO_UPLOAD,

            transcript=transcript.text,

            phone_number=sender_number,

            ai_status=AIProcessingStatus.PROCESSING,

        )

        # ----------------------------------
        # Step 3: AI Intent Extraction
        # ----------------------------------

        ai_result = await AIService.process_transcript(
            transcript.text
        )

        logger.info(
            f"Intent detected: {ai_result.intent}"
        )

        # ----------------------------------
        # Step 4: Business Engine
        # ----------------------------------

        business_result = await BusinessEngine.process(
            db=db,
            ai_response=ai_result,
        )

        # ----------------------------------
        # Step 5: Update Communication
        # ----------------------------------

        if business_result and business_result.get("success"):

            order_id = None

            if business_result.get("order"):

                order_id = business_result["order"].get(
                    "id"
                )

            await CommunicationService.update_success(

                db=db,

                communication=communication,

                ai_response=ai_result.model_dump(),

                order_id=order_id,

            )

        else:

            await CommunicationService.update_failed(

                db=db,

                communication=communication,

                ai_response=ai_result.model_dump(),

            )

        logger.info(
            "Business engine completed successfully."
        )

        logger.info(
            "Audio pipeline completed successfully."
        )

        return {

            "success": True,

            "transcript": transcript.text,

            "intent": ai_result.intent,

            "analysis": ai_result.model_dump(),

            "result": business_result,

        }

    @classmethod
    async def process_text(
        cls,
        db: Session,
        text: str,
        source: str = "whatsapp",
        sender_number: str | None = None,
    ):

        logger.info("Starting AI text pipeline.")

        # ----------------------------------
        # Step 1: Save Communication
        # ----------------------------------

        communication = await CommunicationService.create_entry(

            db=db,

            source=CommunicationSource.WHATSAPP,

            transcript=text,

            phone_number=sender_number,

            ai_status=AIProcessingStatus.PROCESSING,

        )

        # ----------------------------------
        # Step 2: AI Intent Extraction
        # ----------------------------------

        ai_result = await AIService.process_transcript(
            text
        )

        logger.info(
            f"Intent detected: {ai_result.intent}"
        )

        # ----------------------------------
        # Step 3: Business Engine
        # ----------------------------------

        business_result = await BusinessEngine.process(
            db=db,
            ai_response=ai_result,
        )

        # ----------------------------------
        # Step 4: Update Communication
        # ----------------------------------

        if business_result and business_result.get("success"):

            order_id = None

            if business_result.get("order"):

                order_id = business_result["order"].get(
                    "id"
                )

            await CommunicationService.update_success(

                db=db,

                communication=communication,

                ai_response=ai_result.model_dump(),

                order_id=order_id,

            )

        else:

            await CommunicationService.update_failed(

                db=db,

                communication=communication,

                ai_response=ai_result.model_dump(),

            )

        logger.info(
            "Business engine completed successfully."
        )

        logger.info(
            "Text pipeline completed successfully."
        )

        return {

            "success": True,

            "transcript": text,

            "intent": ai_result.intent,

            "analysis": ai_result.model_dump(),

            "result": business_result,

        }