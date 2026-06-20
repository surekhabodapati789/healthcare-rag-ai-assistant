from langchain_openai import ChatOpenAI
from langchain_core.tools import tool


@tool
def search_documents_tool(query: str) -> str:
    """Search uploaded healthcare documents for relevant policy information."""
    from backend.app.tools import search_healthcare_document
    return search_healthcare_document(query)


@tool
def summarize_policy_tool() -> str:
    """Summarize the uploaded healthcare policy document."""
    from backend.app.tools import summarize_healthcare_policy
    return summarize_healthcare_policy()


@tool
def compliance_check_tool(question: str) -> str:
    """Check policy-related or compliance-style questions using uploaded healthcare documents."""
    from backend.app.tools import check_policy_compliance
    return check_policy_compliance(question)


def get_agent_response(question: str):
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

    tools = [
        search_documents_tool,
        summarize_policy_tool,
        compliance_check_tool
    ]

    llm_with_tools = llm.bind_tools(tools)

    response = llm_with_tools.invoke(question)

    return response