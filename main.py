from orchestrator.pipeline import run_pipeline

if __name__ == "__main__":
    topic = input("Enter news topic: ")
    final_article = run_pipeline(topic)

    print("\n=== FINAL ARTICLE ===\n")
    print(final_article)
