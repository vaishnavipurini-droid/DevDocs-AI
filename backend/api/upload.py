from fastapi import APIRouter, UploadFile, File, HTTPException
import shutil
import os

from backend.rag.universal_loader import load_all_documents
from backend.rag.chunker import split_documents
from backend.rag.embeddings import get_embeddings
from backend.rag.vector_store import build_vector_store
from backend.rag.retriever import refresh_retriever

router = APIRouter()


def get_upload_folder(filename):

    extension = filename.split(".")[-1].lower()

    mapping = {
        "pdf": "knowledge_base/pdfs",
        "txt": "knowledge_base/txt",
        "docx": "knowledge_base/docx",
        "json": "knowledge_base/jsons",
        "csv": "knowledge_base/csvs"
    }

    return mapping.get(extension)


@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):

    upload_folder = get_upload_folder(file.filename)

    if upload_folder is None:
        raise HTTPException(
            status_code=400,
            detail="Unsupported file type"
        )

    os.makedirs(upload_folder, exist_ok=True)

    file_path = os.path.join(upload_folder, os.path.basename(file.filename))

    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Load all documents
        docs = load_all_documents()

        if not docs:
            raise ValueError("No documents found")

        # Split documents
        chunks = split_documents(docs)

        # Generate embeddings
        embeddings = get_embeddings()

        # Rebuild FAISS index
        build_vector_store(chunks, embeddings)

        # Refresh retriever
        refresh_retriever()

        return {
            "message": f"{file.filename} uploaded and indexed successfully",
            "documents_loaded": len(docs),
            "chunks_created": len(chunks)
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Upload or indexing failed: {str(e)}"
        )