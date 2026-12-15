from retriever import retrieve_documents
from generator import load_generator, generate_answer


def main():

    print("Loading LLM...")
    generator = load_generator()

    print("RAG assistant ready!")

    while True:

        query = input("\nYou: ").strip()

        if query.lower() == "exit":
            break

        if not query:
            continue

        results = retrieve_documents(query, n_results=3)
        # print(results)

        context = "\n\n".join(results["documents"][0])
        # print(context)

        answer = generate_answer(
            generator,
            query,
            context
        )

        print(f"\nAssistant: {answer}")


if __name__ == "__main__":
    main()