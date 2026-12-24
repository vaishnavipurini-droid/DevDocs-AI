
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
        # 1. Load existing uploaded documents
        docs = load_all_documents()

        # 2. Load website content
        website_docs = load_website(url)

        # 3. Print diagnostic information
        print("\n===== WEBSITE EXTRACTION TEST =====")
        print("Website URL:", url)
        print("Website documents:", len(website_docs))

        for doc in website_docs:
            print("Source:", doc.metadata.get("source"))
            print("Content preview:", doc.page_content[:300])

        print("==================================\n")

        if not website_docs:
            raise ValueError("No content extracted from website")

        # 4. Combine uploaded documents and website content
        docs.extend(website_docs)

        # 5. Split documents into chunks
        chunks = split_documents(docs)

        # 6. Generate embeddings
        embeddings = get_embeddings()

        # 7. Rebuild FAISS vector index
        build_vector_store(chunks, embeddings)

        # 8. Refresh retriever
        refresh_retriever()

        return {
            "message": "Website indexed successfully",
            "url": url,
            "documents_loaded": len(docs),
            "website_documents": len(website_docs),
            "chunks_created": len(chunks)
        }

    except Exception as e:
        print("Website Ingestion Error:", str(e))

        raise HTTPException(
            status_code=500,
            detail=f"Website indexing failed: {str(e)}"
        )
