"""Personal AI Research Assistant - LangGraph"""
import ast
import operator
from datetime import datetime

import requests
from dotenv import load_dotenv
from langchain_core.messages import AIMessageChunk, SystemMessage
from langchain_core.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_tavily import TavilySearch
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import START, MessagesState, StateGraph
from langgraph.prebuilt import ToolNode, tools_condition

load_dotenv()  # .env file se API keys load karta hai

# ---------- TOOL 1: Tavily Search ----------
tavily_tool = TavilySearch(max_results=3)

# ---------- TOOL 2: Calculator ----------
OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
}


def _evaluate(node):
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in OPERATORS:
        left, right = _evaluate(node.left), _evaluate(node.right)
        if isinstance(node.op, ast.Pow) and abs(right) > 100:
            raise ValueError("Power bohot bari hai")
        return OPERATORS[type(node.op)](left, right)
    if isinstance(node, ast.UnaryOp) and type(node.op) in OPERATORS:
        return OPERATORS[type(node.op)](_evaluate(node.operand))
    raise ValueError("Invalid expression")


@tool
def calculator(expression: str) -> str:
    """Solve a math expression, for example '25 * (4 + 3)'. Use ** for power."""
    try:
        return str(_evaluate(ast.parse(expression, mode="eval").body))
    except Exception as error:
        return f"Calculation error: {error}"


# ---------- TOOL 3: Wikipedia ----------
@tool
def wikipedia_search(query: str) -> str:
    """Get background information about a topic, person or concept from Wikipedia."""
    params = {
        "action": "query",
        "format": "json",
        "generator": "search",
        "gsrsearch": query,
        "gsrlimit": 2,
        "prop": "extracts",
        "exintro": True,
        "explaintext": True,
    }
    try:
        response = requests.get(
            "https://en.wikipedia.org/w/api.php",
            params=params,
            headers={"User-Agent": "StudentAIAssistant/1.0"},
            timeout=15,
        )
        response.raise_for_status()
        pages = response.json().get("query", {}).get("pages", {})
        if not pages:
            return "Wikipedia par kuch nahi mila."
        ordered = sorted(pages.values(), key=lambda page: page["index"])
        return "\n\n".join(
            f"{page['title']}: {page.get('extract', '')[:1500]}" for page in ordered
        )
    except Exception as error:
        return f"Wikipedia error: {error}"


# ---------- TOOL 4: Date & Time ----------
@tool
def get_datetime() -> str:
    """Get the current date, time and day."""
    return datetime.now().astimezone().strftime("%A, %d %B %Y, %I:%M %p (%Z)")


tools = [tavily_tool, calculator, wikipedia_search, get_datetime]

# ---------- System Message (personality) ----------
SYSTEM_PROMPT = """You are Noman's personal AI Research Assistant.
Noman is interested in AI, Generative AI and automation.
Personality: friendly, clear and to the point. Explain concepts with simple examples.
Reply in the language the user writes in (English or Roman Urdu).
Tool rules:
- Latest news or real-time information: use Tavily search.
- Any calculation: use the calculator.
- Background on a topic or person: use Wikipedia.
- Current date, time or day: use get_datetime.
If you are not sure about something, say so."""

# ---------- LLM ----------
llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
llm_with_tools = llm.bind_tools(tools)


# ---------- LangGraph Workflow ----------
def assistant(state: MessagesState):
    messages = [SystemMessage(content=SYSTEM_PROMPT)] + state["messages"]
    return {"messages": [llm_with_tools.invoke(messages)]}


builder = StateGraph(MessagesState)
builder.add_node("assistant", assistant)
builder.add_node("tools", ToolNode(tools))
builder.add_edge(START, "assistant")
builder.add_conditional_edges("assistant", tools_condition)  # tool chahiye ya end?
builder.add_edge("tools", "assistant")  # tool ka result wapas LLM ko

graph = builder.compile(checkpointer=InMemorySaver())  # conversation memory


# ---------- Chat Loop with Streaming ----------
def main():
    config = {"configurable": {"thread_id": "noman-chat"}}
    print("AI Research Assistant ready! Band karne ke liye 'exit' likhein.\n")

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in {"exit", "quit"}:
            print("Allah Hafiz!")
            break
        if not user_input:
            continue

        print("Assistant: ", end="", flush=True)
        try:
            for chunk, _ in graph.stream(
                {"messages": [("user", user_input)]},
                config,
                stream_mode="messages",
            ):
                if isinstance(chunk, AIMessageChunk):
                    for call in chunk.tool_call_chunks:
                        if call.get("name"):
                            print(f"\n[Tool use ho raha hai: {call['name']}]")
                    print(chunk.text, end="", flush=True)
        except Exception as error:
            print(f"\nError: {error}")
        print("\n")


if __name__ == "__main__":
    main()