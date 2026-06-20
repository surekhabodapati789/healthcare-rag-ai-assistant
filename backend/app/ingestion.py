from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter


PDF_PATH = "backend/data/healthcare_policy.pdf"


def load_and_split_pdf():
    loader = PyPDFLoader(PDF_PATH)
    documents = loader.load()

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150
    )

    chunks = text_splitter.split_documents(documents)
    return chunks


if __name__ == "__main__":
    chunks = load_and_split_pdf()
    print(f"Total chunks created: {len(chunks)}")
    print(chunks[0].page_content[:500])