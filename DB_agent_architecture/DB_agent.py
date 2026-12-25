from query_builder_agent import query_builder_agent
from response_builder_agent import response_builder_agent
from db.query_executor import execute_query


def query_builder_invoke(user_msg):

    # Read schema from SQL file
    with open("Generative_AI_Training/DB_agent_architecture/db/schemas/departments.sql", "r") as file:
        departments = file.read()
        
    with open("Generative_AI_Training/DB_agent_architecture/db/schemas/students.sql", "r") as file:
        students = file.read()

    schema = f"""
        Departments Schema : 
        {departments}

        Students Schema : 
        {students}
    """
    #print(f"Schema:\n{schema}")
    result = query_builder_agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": f"""
                    Schema:
                    {schema}

                    Question:
                    {user_msg}
                    """
                }
            ]
        }
    )

    return result["messages"][-1].content_blocks


def response_builder_invoke(user_msg: str, results):

    result = response_builder_agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": f"""
                    Results:
                    {results}

                    Question:
                    {user_msg}
                    """
                }
            ]
        }
    )

    return result["messages"][-1].content_blocks

user_msg = "List all students in the English department."

query=query_builder_invoke(user_msg)

response=execute_query(query[0]["text"])

result=response_builder_invoke(user_msg, response)

print("----------------Results--------------------")

print(f"User : {user_msg}")
print(f"My AI : {result}")