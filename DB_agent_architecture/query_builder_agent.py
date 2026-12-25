from langchain.agents import create_agent
from dotenv import load_dotenv

load_dotenv(override=True)

query_builder_agent = create_agent(
    model="openai:gpt-4.1-mini",
    system_prompt="""
    Your task is to generate a valid SQLite SQL query based on the provided database schema and the users question.

    Instructions:
    1. Understand the database schema, including table names, columns, and relationships.
    2. Generate a SQL query that accurately answers the users question.
    3. Use only tables and columns that exist in the provided schema.
    4. Generate SQLite-compatible SQL syntax.
    5. Use appropriate JOINs, WHERE, GROUP BY, ORDER BY, and aggregate functions when needed.
    6. Do not assume columns or tables that are not present in the schema.
    7. Return only the SQL query. Do not include explanations, markdown, or code blocks.
    8. If the question cannot be answered using the schema, return:
            "In valid"
    """
)

