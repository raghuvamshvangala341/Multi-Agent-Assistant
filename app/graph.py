from langgraph.graph import StateGraph
from langgraph.graph import START
from langgraph.graph import END

from app.state import GraphState

from app.nodes.planner import planner_node
from app.nodes.researcher import researcher_node
from app.nodes.summarizer import summarizer_node
from app.nodes.reviewer import reviewer_node


def build_graph():

    workflow = StateGraph(GraphState)

    # Nodes
    workflow.add_node(
        "planner",
        planner_node,
    )

    workflow.add_node(
        "researcher",
        researcher_node,
    )

    workflow.add_node(
        "summarizer",
        summarizer_node,
    )

    workflow.add_node(
        "reviewer",
        reviewer_node,
    )

    # Flow
    workflow.add_edge(
        START,
        "planner",
    )

    workflow.add_edge(
        "planner",
        "researcher",
    )

    workflow.add_edge(
        "researcher",
        "summarizer",
    )

    workflow.add_edge(
        "summarizer",
        "reviewer",
    )

    workflow.add_edge(
        "reviewer",
        END,
    )

    return workflow.compile()


graph = build_graph()