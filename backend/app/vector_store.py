from dotenv import load_dotenv
import os

load_dotenv("backend/.env")

from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from backend.app.ingestion import load_and_split_pdf


def create_vector_store():
    api_key = os.getenv("OPENAI_API_KEY")

    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-small",
        api_key=api_key
    )

    chunks = load_and_split_pdf()

    vectorstore = FAISS.from_documents(chunks, embeddings)

    vectorstore.save_local("backend/faiss_index")

    print("Vector store created successfully")


if __name__ == "__main__":
    create_vector_store()