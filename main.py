from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import JSONResponse
from extract import processar_pdf

app = FastAPI()


@app.post("/upload", tags=["PDF Upload"])
async def upload_pdf(file: UploadFile = File(...)):
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="O arquivo deve ser um PDF.")
    
    try:
        conteudo_processado = processar_pdf(file.file)
        return JSONResponse(content=conteudo_processado)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao processar PDF: {str(e)}")
