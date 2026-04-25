from agent_v2 import ResearchAgentV2

def main():
    agent = ResearchAgentV2()

    question = input("Research question: ")
    result = agent.run(question)

    print("\nFinal Output:\n")
    print(result)

if __name__ == "__main__":
    main()