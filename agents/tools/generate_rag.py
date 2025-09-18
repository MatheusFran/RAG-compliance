from langchain.agents import tool

from rag.generator import generator_rag
from rag.retriever import retriever_rag

@tool
def rag_tool(query):
    results = retriever_rag(query=query)
    response = generator_rag(results)
    return response
