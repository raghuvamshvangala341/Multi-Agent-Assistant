from app.graph import graph


def main():

    print("=" * 80)
    print("Multi-Agent Research Assistant")
    print("=" * 80)

    while True:

        question = input("\nEnter your research question (or 'exit'): ").strip()

        if question.lower() in {"exit", "quit"}:
            print("\nGoodbye!")
            break

        initial_state = {

            "question": question,

            "planner_output": None,

            "research_output": None,

            "summary_output": None,

            "review_output": None,

            "final_answer": None,

        }

        try:

            result = graph.invoke(initial_state)

            print("\n" + "=" * 80)
            print("EXECUTIVE SUMMARY")
            print("=" * 80)

            print(result["summary_output"].executive_summary)

            print("\n" + "=" * 80)
            print("COMPARISON TABLE")
            print("=" * 80)

            print(result["summary_output"].comparison_table)

            print("\n" + "=" * 80)
            print("KEY POINTS")
            print("=" * 80)

            for point in result["summary_output"].key_points:
                print(f"• {point}")

            print("\n" + "=" * 80)
            print("RECOMMENDATION")
            print("=" * 80)

            print(result["summary_output"].recommendation)

            print("\n" + "=" * 80)
            print("QUALITY REVIEW")
            print("=" * 80)

            review = result["review_output"]

            print(f"Status        : {review.status}")
            print(f"Quality Score : {review.quality_score}/100")

            if review.detected_issues:
                print("\nDetected Issues:")
                for issue in review.detected_issues:
                    print(f"- {issue}")

            if review.missing_information:
                print("\nMissing Information:")
                for item in review.missing_information:
                    print(f"- {item}")

            if review.revision_requests:
                print("\nRevision Requests:")
                for request in review.revision_requests:
                    print(f"- {request}")

        except Exception as e:

            print(f"\nError: {e}")


if __name__ == "__main__":
    main()