
import os
import json
import pandas as pd

from langchain_core.documents import Document

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    Docx2txtLoader
)


def load_all_documents():

    documents = []

    folders = {
        "pdfs": "knowledge_base/pdfs",
        "txt": "knowledge_base/txt",
        "docx": "knowledge_base/docx",
        "jsons": "knowledge_base/jsons",
        "csvs": "knowledge_base/csvs"
    }

    # Create missing folders automatically
    for folder in folders.values():
        os.makedirs(folder, exist_ok=True)

    # PDF FILES
    for file in os.listdir(folders["pdfs"]):
        if file.lower().endswith(".pdf"):
            path = os.path.join(folders["pdfs"], file)
            docs = PyPDFLoader(path).load()

            for doc in docs:
                doc.metadata["source"] = file

            documents.extend(docs)

    # TXT FILES
    for file in os.listdir(folders["txt"]):
        if file.lower().endswith(".txt"):
            path = os.path.join(folders["txt"], file)
            docs = TextLoader(path).load()

            for doc in docs:
                doc.metadata["source"] = file

            documents.extend(docs)

    # DOCX FILES
    for file in os.listdir(folders["docx"]):
        if file.lower().endswith(".docx"):
            path = os.path.join(folders["docx"], file)
            docs = Docx2txtLoader(path).load()

            for doc in docs:
                doc.metadata["source"] = file

            documents.extend(docs)

    # JSON FILES
    for file in os.listdir(folders["jsons"]):
        if file.lower().endswith(".json"):
            path = os.path.join(folders["jsons"], file)

            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)

            documents.append(
                Document(
                    page_content=json.dumps(data, indent=2),
                    metadata={"source": file}
                )
            )

    # CSV FILES
    for file in os.listdir(folders["csvs"]):
        if file.lower().endswith(".csv"):
            path = os.path.join(folders["csvs"], file)
            df = pd.read_csv(path)

            documents.append(
                Document(
                    page_content=df.to_string(),
                    metadata={"source": file}
                )
            )

    print("\n========== DOCUMENTS LOADED ==========")

    for doc in documents:
        print(doc.metadata)

    print("======================================\n")

    return documents
