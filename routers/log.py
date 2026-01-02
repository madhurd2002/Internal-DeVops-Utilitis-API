from fastapi import APIRouter, HTTPException, UploadFile
from services.Log_analysis import analyze_log

router = APIRouter()

@router.post("/upload")
async def upload_log(file: UploadFile):
    try:
        if not file.filename.endswith(".log"):
            raise HTTPException(status_code=400, detail='only .log files are allowed')
        
        content= await file.read()
        return analyze_log(content)
    
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

