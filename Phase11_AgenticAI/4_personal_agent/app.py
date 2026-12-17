from agent import run_agent
from model import load_model

def main():

    print("Loading LLM...")
    generator = load_model()

    print("Agent ready!")

    while True:

        task = input("\nYou: ").strip()

        if task.lower() == "exit":
            break

        if not task:
            continue

        result = run_agent(task, generator)

        print("\nAgent:", result["answer"])


if __name__ == "__main__":
    main()