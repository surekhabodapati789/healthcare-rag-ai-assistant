chat_history = []


def add_message(role: str, content: str):
    chat_history.append({"role": role, "content": content})


def get_chat_history():
    return chat_history[-6:]


def clear_chat_history():
    chat_history.clear()
    return {"message": "Chat history cleared"}