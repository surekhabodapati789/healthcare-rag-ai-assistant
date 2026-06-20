from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

from backend.app.retriever import get_retriever
from backend.app.memory import add_message, get_chat_history


def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)


def format_history():
    history = get_chat_history()
    return "\n".join([f"{msg['role']}: {msg['content']}" for msg in history])


def answer_question(question: str):
    retriever = get_retriever()
    docs = retriever.invoke(question)

    context = format_docs(docs)
    chat_history = format_history()

    prompt = ChatPromptTemplate.from_template("""
You are a helpful healthcare document assistant.

Answer the user's question only using the uploaded document context.
Use chat history only to understand follow-up questions.

Chat History:
{chat_history}

Document Context:
{context}

User Question:
{question}

If the answer is not in the document context, say:
"I could not find this information in the uploaded document."
""")

    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    chain = prompt | llm

    response = chain.invoke({
        "chat_history": chat_history,
        "context": context,
        "question": question
    })

    add_message("user", question)
    add_message("assistant", response.content)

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