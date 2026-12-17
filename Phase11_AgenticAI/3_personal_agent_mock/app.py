from agent import run_agent


def main():

    print("Personal AI Agent")

    while True:

        task = input("\nYou: ").strip()

        if task.lower() == "exit":
            print("Goodbye!")
            break

        if not task:
            continue

        result = run_agent(task)

        print("\nAgent:", result["answer"])
        print("Status:", result["status"])
        print("Steps:", result["steps"])


if __name__ == "__main__":
    main()