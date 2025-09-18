from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import InMemorySaver
from agents.model.llama import llm_w
from agents.prompt.prompt_summary import prompt_summary
from agents.tools.generate_rag import rag_tool

checkpointer = InMemorySaver()

agent_summary = create_react_agent(
    model=llm_w,
    tools=[rag_tool],
    prompt=prompt_summary,
    checkpointer=checkpointer
)
