from backend.app.retriever import get_retriever


def search_healthcare_document(query: str):
    retriever = get_retriever()
    docs = retriever.invoke(query)

    return "\n\n".join(doc.page_content for doc in docs)


def summarize_healthcare_policy():
    return search_healthcare_document("Summarize the main healthcare policy topics in this document")


def check_policy_compliance(question: str):
    return search_healthcare_document(question)