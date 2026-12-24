
from fastapi import APIRouter, HTTPException

from backend.rag.web_loader import load_website
from backend.rag.universal_loader import load_all_documents
from backend.rag.chunker import split_documents
from backend.rag.embeddings import get_embeddings
from backend.rag.vector_store import build_vector_store
from backend.rag.retriever import refresh_retriever

router = APIRouter()


@router.post("/ingest-website")
def ingest_website(url: str):

    try:
        # Load existing uploaded documents
        docs = load_all_documents()

        # Load website content
        website_docs = load_website(url)

        if not website_docs:
            raise ValueError("No content extracted from website")

        # Combine existing documents and website content
        docs.extend(website_docs)

        # Split documents into chunks
        chunks = split_documents(docs)

        # Generate embeddings
        embeddings = get_embeddings()

        # Rebuild FAISS index
        build_vector_store(chunks, embeddings)

        # Refresh retriever
        refresh_retriever()

        return {
            "message": "Website indexed successfully",
            "url": url,
            "documents_loaded": len(docs),
            "chunks_created": len(chunks)
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Website indexing failed: {str(e)}"
        )
