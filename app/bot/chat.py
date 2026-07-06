import os
from dotenv import load_dotenv
import google.generativeai as genai
from app.db.chroma import collection

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-3.5-flash")

def detect_source(question):
    question = question.lower()
    if "pit" in question:
        return "pit_stop"
    if ("race control" in question
        or "yellow" in question
        or "flag" in question
        or "safety car" in question
        or "vsc" in question
    ):
        return "race_control"
    return None


def retrieve(question, n_results=10):
    source = detect_source(question)
    if source:
        results = collection.query(
            query_texts=[question],
            n_results=n_results,
            where={
                "source": source
            }
        )
    else:
        results = collection.query(
            query_texts=[question],
            n_results=n_results
        )
    return results["documents"][0]


def answer_question(question):
    context_docs = retrieve(question)
    context = "\n".join(context_docs)
    print("\nRetrieved Context:\n")
    print(context)
    print("\n" + "=" * 80)
    prompt = f"""
            You are a Formula 1 race assistant.
            Use ONLY the supplied context.
            If the answer is not present in the context,
            say that the information is not available.
            Context:
            {context}
            Question:
            {question}
            """

    response = model.generate_content(prompt)
    return response.text


if __name__ == "__main__":
    print("F1 RAG Chatbot")
    print("Type 'exit' to quit")
    while True:
        question = input("\nQuestion: ")
        if question.lower() == "exit":
            break
        try:
            answer = answer_question(question)
            print("\nAnswer:")
            print(answer)
        except Exception as e:
            print(f"\nError: {e}")