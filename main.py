
from chains.pipeline import run_pipeline


def main():

    print("\n===================================")
    print("   MULTI-AGENT RESEARCH SYSTEM")
    print("===================================")

    print("\nWelcome! Enter your research topic.")
    print("Type 'exit' to stop the application.")

    while True:

        query = input("\nEnter your research query: ")

        if query.lower() == "exit":
            print("\nThank you for using Multi-Agent Research System!")
            break

        if not query.strip():
            print("Please enter a valid research query.")
            continue

        try:
            print("\nResearching your topic...")
            print("Please wait...\n")

            result = run_pipeline(query)

            print("\n========== FINAL RESEARCH REPORT ==========\n")
            print(result)
            print("\n===========================================\n")

        except Exception as e:
            print(f"\nError: {e}")


if __name__ == "__main__":
    main()
