from agent_v3 import ResearchAgentV3

def main():
    agent = ResearchAgentV3()

    question = input("Research question: ")
    result = agent.run(question)

    print("\nFinal Answer:\n")
    print(result)

if __name__ == "__main__":
    main()