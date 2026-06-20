from dotenv import load_dotenv
import os

load_dotenv("backend/.env")

from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings


def get_retriever():
    api_key = os.getenv("OPENAI_API_KEY")

    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-small",
        api_key=api_key
    )

    vectorstore = FAISS.load_local(
        "backend/faiss_index",
        embeddings,
        allow_dangerous_deserialization=True
    )

    return vectorstore.as_retriever(search_kwargs={"k": 3})


if __name__ == "__main__":
    retriever = get_retriever()
    docs = retriever.invoke("What is this healthcare document about?")

    for doc in docs:
        print(doc.page_content[:300])
        print("-" * 50)