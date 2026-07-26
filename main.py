from retrieval.retrieval import retrieve
from llm.groq_Api import generate_answer


def main():

    print("RAG Chatbot")
    print("Type 'exit' to quit.\n")

    while True:

        question = input("You: ")

        if question.lower() == "exit":
            break

        matches = retrieve(question)

        context = ""

        for match in matches:
            context += match["metadata"]["text"] + "\n\n"

        answer = generate_answer(question, context)

        print("\nAssistant:")
        print(answer)
        print()


if __name__ == "__main__":
    main()