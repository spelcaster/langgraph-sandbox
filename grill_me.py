import sys

from typing import TypedDict, Optional
from pathlib import Path

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END
from langchain_anthropic import ChatAnthropic

load_dotenv()

class SddState(TypedDict):
    idea: str
    grill_me_notes: Optional[str]

# Used by Discovery phase
#chat_llm = ChatOpenAI(
#    model="gpt-4o-mini",
#    temperature=0.2,
#)

chat_llm = ChatAnthropic(
    model_name="claude-haiku-4-5",
    timeout=60,
    stop=None,
)

def load_skills_agent(agent_name: str) -> str:
    path = Path(f".agents/skills/{agent_name}/SKILL.md")

    if not path.exists():
        raise FileNotFoundError(
            f"Could not find agent file: {path}. "
            "Check your agents directory."
        )

    return path.read_text(encoding="utf-8")


def grill_me_node(state: SddState) -> dict:
    agentContext = load_skills_agent("grill-me")

    response = chat_llm.invoke(
        [
            {
                "role": "system",
                "content": agentContext,
            },
            {
                "role": "user",
                "content": f"""
{state["idea"]}
""",
            },
        ]
    )

    return {
        "grill_me_notes": response.content
    }


graph_builder = StateGraph(SddState)

graph_builder.add_node("grill_me", grill_me_node)

graph_builder.add_edge(START, "grill_me")
graph_builder.add_edge("grill_me", END)

graph = graph_builder.compile()

if __name__ == "__main__":
    idea = input("My silly idea is: ").strip()

    if idea.lower() in {"exit", "quit"}:
        print("Goodbye! 👋")
        sys.exit(0)
    if not idea:
        sys.exit(0)

    result = graph.invoke(
        {
            "idea": f"I want to change the world! Can you help me with this silly idea {idea}",
            "grill_me_notes": None,
        }
    )

    print("\n=== GRILL ME NOTES ===\n")
    print(result["grill_me_notes"])
