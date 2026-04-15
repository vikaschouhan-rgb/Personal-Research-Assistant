from agent.research_agent import run_agent

print("Personal Research Assistant")

while True:

    query = input("\nYou: ")

    if query == "exit":
        break

    response = run_agent(query)

    print("\nAgent:", response)