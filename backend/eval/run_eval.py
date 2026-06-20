import json
from backend.app.rag_chain import answer_question


def run_eval():
    with open("backend/eval/questions.json", "r") as file:
        questions = json.load(file)

    for item in questions:
        print("\nQuestion:", item["question"])
        result = answer_question(item["question"])
        print("Answer:", result["answer"])
        print("Expected:", item["expected"])
        print("-" * 80)


if __name__ == "__main__":
    run_eval()