from dotenv import load_dotenv
import os
load_dotenv()

from graph import graph

result = graph.invoke(
{
    "question":
    "Tell me about The Electronics Components Manufacturing Scheme?"
}
)
print("\nFinal Answer:")
print("\n" + result["answer"])