from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile"
)

def writer_agent(state):

    prompt = f"""
    Question:
    {state['question']}

    Notes:
    {state['notes']}

    Answer the question.
    """

    response = llm.invoke(prompt)

    return {
        "answer": response.content
    }