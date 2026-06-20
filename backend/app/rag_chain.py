from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

from backend.app.retriever import get_retriever


def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)


def answer_question(question: str):
    retriever = get_retriever()
    docs = retriever.invoke(question)

    context = format_docs(docs)

    prompt = ChatPromptTemplate.from_template("""
You are a helpful healthcare document assistant.

Answer the user's question only using the context below.
If the answer is not in the context, say:
"I could not find this information in the uploaded document."

Context:
{context}

Question:
{question}
""")

    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

    chain = prompt | llm

    response = chain.invoke({
        "context": context,
        "question": question
    })

    sources = []
    for doc in docs:
        sources.append({
            "content": doc.page_content[:300],
            "source": doc.metadata.get("source", "uploaded PDF")
        })

    return {
        "answer": response.content,
        "sources": sources
    }


if __name__ == "__main__":
    result = answer_question("What is this document about?")
    print(result["answer"])