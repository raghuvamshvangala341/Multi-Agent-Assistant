import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st

from app.graph import graph

# ==========================================================
# Page Configuration
# ==========================================================

st.set_page_config(
    page_title="Multi-Agent Ai Assistant",
    page_icon="🤖",
    layout="wide",
)

# ==========================================================
# Session State
# ==========================================================

if "result" not in st.session_state:
    st.session_state.result = None

if "question" not in st.session_state:
    st.session_state.question = ""

# ==========================================================
# Sidebar
# ==========================================================

with st.sidebar:

    st.title("🤖 Multi-Agent Ai Assistant")

    st.divider()

    st.subheader("LLM")

    st.success("Groq")

    st.caption("Model: Llama 3.3 70B")

    st.divider()

    st.subheader("Search")

    st.info("Tavily")

    st.divider()

    st.subheader("Workflow")

    st.markdown("""
1. Planner

↓

2. Researcher

↓

3. Summarizer

↓

4. Reviewer
""")

    st.divider()

    if st.button(
        "🗑 Clear Results",
        use_container_width=True,
    ):

        st.session_state.result = None
        st.session_state.question = ""

        st.rerun()

# ==========================================================
# Header
# ==========================================================

st.title("🤖 Multi-Agent Ai Assistant")

st.caption(
    "Powered by LangGraph • Groq • Tavily"
)

st.divider()

question = st.text_area(
    "Enter your research question",
    value=st.session_state.question,
    height=120,
    placeholder="Example: Compare GPT-4, Claude and Gemini for enterprise document analysis.",
)

# ==========================================================
# Run Workflow
# ==========================================================

if st.button(
    "🚀 Start Research",
    use_container_width=True,
):

    if not question.strip():

        st.warning(
            "Please enter a research question."
        )

    else:

        st.session_state.question = question

        initial_state = {

            "question": question,

            "planner_output": None,

            "research_output": None,

            "summary_output": None,

            "review_output": None,

            "final_answer": None,

        }

        with st.spinner(
            "Running Planner → Researcher → Summarizer → Reviewer..."
        ):

            try:

                st.session_state.result = graph.invoke(
                    initial_state
                )

            except Exception as e:

                st.error(f"Workflow failed:\n\n{e}")

                st.stop()

# ==========================================================
# Display Results
# ==========================================================

if st.session_state.result is not None:

    result = st.session_state.result

    planner = result["planner_output"]
    research = result["research_output"]
    summary = result["summary_output"]
    review = result["review_output"]

    st.success("Research Completed Successfully")

    st.divider()

    # ======================================================
    # Metrics
    # ======================================================

    st.subheader("📈 Workflow Metrics")

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        st.metric(
            "Planner Queries",
            len(planner.research_queries),
        )

    with c2:

        st.metric(
            "Findings",
            len(research.findings),
        )

    with c3:

        st.metric(
            "Confidence",
            f"{research.confidence_score:.2f}",
        )

    with c4:

        st.metric(
            "Quality",
            f"{review.quality_score}/100",
        )

    st.divider()

    # ======================================================
    # Tabs
    # ======================================================

    tab1, tab2, tab3, tab4, tab5 = st.tabs(
        [
            "📄 Final Report",
            "📋 Planner",
            "🔍 Research",
            "📝 Summary",
            "✅ Reviewer",
        ]
    )
    # ======================================================
    # Final Report
    # ======================================================

    with tab1:

        st.subheader("📄 Executive Summary")
        st.write(summary.executive_summary)

        st.divider()

        st.subheader("📊 Comparison Table")
        st.markdown(summary.comparison_table)

        st.divider()

        st.subheader("⭐ Key Points")

        for point in summary.key_points:
            st.markdown(f"- {point}")

        st.divider()

        st.subheader("💡 Recommendation")
        st.info(summary.recommendation)

        st.divider()

        st.subheader("✅ Review")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Status", review.status)

        with col2:
            st.metric(
                "Quality Score",
                f"{review.quality_score}/100",
            )

        if review.detected_issues:

            st.subheader("⚠️ Detected Issues")

            for issue in review.detected_issues:
                st.write(f"- {issue}")

        if review.missing_information:

            st.subheader("📌 Missing Information")

            for item in review.missing_information:
                st.write(f"- {item}")

        if review.revision_requests:

            st.subheader("🛠 Revision Requests")

            for request in review.revision_requests:
                st.write(f"- {request}")

    # ======================================================
    # Planner Tab
    # ======================================================

    with tab2:

        st.subheader("🎯 Objective")
        st.write(planner.objective)

        st.divider()

        st.subheader("📋 Subtasks")

        for task in planner.subtasks:
            st.markdown(f"- {task}")

        st.divider()

        st.subheader("🔎 Research Queries")

        for query in planner.research_queries:
            st.markdown(f"- {query}")

        st.divider()

        st.subheader("📦 Expected Output")

        for item in planner.expected_output:
            st.markdown(f"- {item}")

    # ======================================================
    # Research Tab
    # ======================================================

    with tab3:

        st.subheader("📚 Findings")

        for idx, finding in enumerate(research.findings, start=1):

            st.markdown(f"### Finding {idx}")

            st.write(f"**Topic:** {finding.topic}")

            st.write(finding.content)

            st.caption(f"Source: {finding.source}")

            st.divider()

        st.subheader("🔗 Citations")

        if research.citations:

            for citation in research.citations:
                st.markdown(f"- {citation}")

        else:

            st.info("No citations available.")

        st.divider()

        st.subheader("📄 Retrieved Documents")

        if research.retrieved_documents:

            for document in research.retrieved_documents:
                st.markdown(f"- {document}")

        else:

            st.info("No retrieved documents available.")

        st.divider()

        st.metric(
            "Research Confidence",
            f"{research.confidence_score:.2f}",
        )

        if hasattr(research, "execution_metadata"):

            st.divider()

            st.subheader("⚙️ Execution Metadata")

            st.json(research.execution_metadata)

    # ======================================================
    # Summary Tab
    # ======================================================

    with tab4:

        st.subheader("📄 Executive Summary")
        st.write(summary.executive_summary)

        st.divider()

        st.subheader("📊 Comparison Table")
        st.markdown(summary.comparison_table)

        st.divider()

        st.subheader("⭐ Key Points")

        for point in summary.key_points:
            st.markdown(f"- {point}")

        st.divider()

        st.subheader("💡 Recommendation")
        st.info(summary.recommendation)

    # ======================================================
    # Reviewer Tab
    # ======================================================

    with tab5:

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Status", review.status)

        with col2:
            st.metric(
                "Quality Score",
                f"{review.quality_score}/100",
            )

        st.divider()

        st.subheader("⚠️ Detected Issues")

        if review.detected_issues:

            for issue in review.detected_issues:
                st.markdown(f"- {issue}")

        else:

            st.success("No issues detected.")

        st.divider()

        st.subheader("📌 Missing Information")

        if review.missing_information:

            for item in review.missing_information:
                st.markdown(f"- {item}")

        else:

            st.success("No missing information.")

        st.divider()

        st.subheader("🛠 Revision Requests")

        if review.revision_requests:

            for request in review.revision_requests:
                st.markdown(f"- {request}")

        else:

            st.success("No revision requests.")