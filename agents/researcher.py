from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile"
)

def researcher_agent(state):

    print("\nContext received:")
    print(state["context"][:1000])

    response = llm.invoke(
        f"""
        Context:
        {state['context']}

        Summarize it.
        """
    )

    return {"notes": response.content}