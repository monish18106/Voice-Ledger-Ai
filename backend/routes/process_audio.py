# required imports

from pathlib import Path
import shutil

from fastapi import APIRouter
from fastapi import Depends
from fastapi import File
from fastapi import HTTPException
from fastapi import UploadFile
from sqlalchemy.orm import Session

from database.session import get_db
from services.pipeline_service import PipelineService

router = APIRouter(
    prefix="/process-audio",
    tags=["Audio Pipeline"],
)

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)


@router.post("/")
async def process_audio(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):

    file_path = UPLOAD_DIR / file.filename

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    try:

        result = await PipelineService.process_audio(
            db=db,
            audio_path=str(file_path),
        )

        return result

    except ValueError as exc:

        raise HTTPException(
            status_code=400,
            detail=str(exc),
        )

    except Exception as exc:

        raise HTTPException(
            status_code=500,
            detail=f"Internal server error: {exc}",
        )

    finally:

        if file_path.exists():
            file_path.unlink()