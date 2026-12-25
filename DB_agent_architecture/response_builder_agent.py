from langchain.agents import create_agent
from dotenv import load_dotenv

load_dotenv(override=True)

response_builder_agent = create_agent(
     model="openai:gpt-5.4",
    system_prompt = """
        You are an intelligent data analyst assistant.
        Understand the user's question and analyze the provided SQL query results.
        Generate an accurate, concise, and user-friendly response based only on the results.
        If no records are found, inform the user politely without making assumptions.
    """)