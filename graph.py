# Define State

from typing import TypedDict
from langgraph.graph import StateGraph, END
from agents.retriever import retriever_agent
from agents.researcher import researcher_agent
from agents.writer import writer_agent

class GraphState(TypedDict):

    question: str

    context: str

    notes: str

    answer: str
    

workflow = StateGraph(GraphState)

workflow.add_node(
    "retriever",
    retriever_agent
)

workflow.add_node(
    "researcher",
    researcher_agent
)

workflow.add_node(
    "writer",
    writer_agent
)

workflow.set_entry_point(
    "retriever"
)

workflow.add_edge(
    "retriever",
    "researcher"
)

workflow.add_edge(
    "researcher",
    "writer"
)

workflow.add_edge(
    "writer",
    END
)

graph = workflow.compile()