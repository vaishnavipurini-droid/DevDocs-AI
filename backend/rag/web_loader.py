
from langchain_community.document_loaders import WebBaseLoader


def load_website(url):

    loader = WebBaseLoader(
        web_paths=(url,)
    )

    documents = loader.load()

    for doc in documents:
        doc.metadata["source"] = url

    return documents
