import os
from typing import Dict, List, Any
# pyrefly: ignore [missing-import]
from dotenv import load_dotenv
# pyrefly: ignore [missing-import]
from langchain_google_genai import ChatGoogleGenerativeAI
# pyrefly: ignore [missing-import]
from langchain_community.tools.tavily_search import TavilySearchResults
# pyrefly: ignore [missing-import]
from langchain_experimental.tools import PythonREPLTool
# pyrefly: ignore [missing-import]
from langchain_core.messages import SystemMessage, AIMessage, ToolMessage
# pyrefly: ignore [missing-import]
from langgraph.prebuilt import ToolNode, tools_condition
# pyrefly: ignore [missing-import]
from langgraph.graph import StateGraph, START, END, MessagesState

# Load environment variables
load_dotenv()

# Map GEMINI_API_KEY to GOOGLE_API_KEY if needed by ChatGoogleGenerativeAI
if "GEMINI_API_KEY" in os.environ and "GOOGLE_API_KEY" not in os.environ:
    os.environ["GOOGLE_API_KEY"] = os.environ["GEMINI_API_KEY"]

# 1. Initialize tools
# Tavily search tool for querying the web
search_tool = TavilySearchResults(max_results=3)

# Python REPL tool for writing and executing code locally
python_tool = PythonREPLTool()

# Combine them into a tools list
tools = [search_tool, python_tool]

# 2. Initialize Gemini model (as the "brain") and bind the tools to it
# We use gemini-1.5-flash as it is fast and highly capable of tool calling
model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash",
    temperature=0
).bind_tools(tools)

# 3. Define the Agent Node logic
def agent_node(state: MessagesState) -> Dict[str, Any]:
    """Invokes the model with the current conversation history (messages state)."""
    messages = state["messages"]
    
    # Define a clean system prompt to instruct the agent to structure its responses nicely
    system_prompt = SystemMessage(
        content=(
            "You are a helpful, professional, and clear AI assistant. "
            "Please format your responses in a highly structured, clean, and elegant manner.\n\n"
            "Guidelines:\n"
            "1. **Use Structure**: Break down complex answers into logical sections with clear markdown headings (e.g., ### Section Name).\n"
            "2. **Use Lists**: Use bullet points or numbered lists to present multiple items, steps, or details.\n"
            "3. **Readability**: Keep sentences clear and concise. Avoid dense blocks of text.\n"
            "4. **Formatting**: Use bold text (`**word**`) to highlight key metrics, terms, or important details.\n"
            "5. **Clean Synthesis**: Never output raw API JSON, unformatted dictionary structures, or raw tool stdout. "
            "Always read the tool results, digest them, and explain the key findings in natural, professional English."
        )
    )
    
    response = model.invoke([system_prompt] + messages)
    return {"messages": [response]}

# 4. Construct the LangGraph workflow graph
# We use the built-in MessagesState which automatically appends messages
workflow = StateGraph(MessagesState)

# Add our nodes to the graph
workflow.add_node("agent", agent_node)
workflow.add_node("tools", ToolNode(tools))

# Define the flow connections (edges)
# The flow starts at the agent node
workflow.add_edge(START, "agent")

# After the agent node executes, decide whether to go to tools or stop (END)
workflow.add_conditional_edges(
    "agent",
    tools_condition,  # Built-in helper that inspects tool calls in the message
)

# After tool execution is complete, loop back to the agent node so it can
# synthesize the results and formulate its next response.
workflow.add_edge("tools", "agent")

# Compile the graph into an executable application
app = workflow.compile()
def format_message_content(content: Any) -> str:
    """Formats the message content. Handles both strings and list of dicts (for Google GenAI blocks)."""
    if isinstance(content, str):
        return content
    elif isinstance(content, list):
        text_parts = []
        for part in content:
            if isinstance(part, dict):
                if part.get("type") == "text":
                    text_parts.append(part.get("text", ""))
                elif "text" in part:
                    text_parts.append(part["text"])
            elif isinstance(part, str):
                text_parts.append(part)
        return "".join(text_parts)
    return str(content)

# 5. Simple interactive CLI loop for testing
if __name__ == "__main__":
    print("====================================================")
    print("Welcome to your local Agentic AI CLI!")
    print("Type 'exit', 'quit', or 'q' to end the session.")
    print("====================================================")
    
    # Simple loop to chat with the agent
    while True:
        try:
            user_input = input("\nYou: ").strip()
            if not user_input:
                continue
            if user_input.lower() in ["exit", "quit", "q"]:
                print("Goodbye!")
                break
            
            # Start the graph with the user's message
            events = app.stream(
                {"messages": [("user", user_input)]},
                stream_mode="values"
            )
            
            # Stream/print the updates from the graph execution
            last_message = None
            for event in events:
                if "messages" in event:
                    new_messages = event["messages"]
                    latest_msg = new_messages[-1]
                    if latest_msg != last_message:
                        last_message = latest_msg
                        # If the agent calls tools, notify the user
                        if isinstance(last_message, AIMessage) and last_message.tool_calls:
                            for tool_call in last_message.tool_calls:
                                print(f"\n⚙️  [Agent] Running tool '{tool_call['name']}'...")
                        # If the tools return results, notify the user
                        elif isinstance(last_message, ToolMessage):
                            print(f"✅ [Tool] '{last_message.name}' completed execution.")
            
            # Print the final synthesized response from the agent
            if last_message and isinstance(last_message, AIMessage) and not last_message.tool_calls:
                print(f"\nAgent:\n{format_message_content(last_message.content)}")
                
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"\nAn error occurred: {e}")
