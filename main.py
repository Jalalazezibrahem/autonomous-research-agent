from agent import ResearchAgent

def main():
    agent = ResearchAgent()

    question = input("Research question: ")
    result = agent.run(question)

    print("\nFinal Answer:\n")
    print(result)

if __name__ == "__main__":
    main()