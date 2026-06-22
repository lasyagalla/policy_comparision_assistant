import streamlit as st

from services.pdf_extractor import extract_text
from services.table_extractor import extract_tables
from services.summarizer import SummarizationAgent
from services.comparator import compare_documents
from agents.impact_agent import ImpactAgent


# ==================================================
# Page Configuration
# ==================================================

st.set_page_config(
    page_title="Policy Comparison Assistant",
    layout="wide"
)

st.title("📄 Policy Comparison Assistant")

st.write(
    "Upload Legacy and Modern Policy PDFs for analysis."
)


# ==================================================
# Session State Initialization
# ==================================================

if "processed" not in st.session_state:
    st.session_state["processed"] = False

if "legacy_text" not in st.session_state:
    st.session_state["legacy_text"] = ""

if "modern_text" not in st.session_state:
    st.session_state["modern_text"] = ""


# ==================================================
# File Uploaders
# ==================================================

legacy_pdf = st.file_uploader(
    "Upload Legacy Policy PDF",
    type=["pdf"],
    key="legacy"
)

modern_pdf = st.file_uploader(
    "Upload Modernized Policy PDF",
    type=["pdf"],
    key="modern"
)


# ==================================================
# Submit Button
# ==================================================

if st.button("Submit"):

    if legacy_pdf is None or modern_pdf is None:

        st.error(
            "Please upload both PDF files."
        )

    else:

        st.success(
            "Both files uploaded successfully."
        )

        summary_agent = SummarizationAgent()

        # ==========================================
        # Legacy Processing
        # ==========================================

        legacy_text = extract_text(
            legacy_pdf
        )

        legacy_pdf.seek(0)

        legacy_tables = extract_tables(
            legacy_pdf
        )

        # ==========================================
        # Modern Processing
        # ==========================================

        modern_text = extract_text(
            modern_pdf
        )

        modern_pdf.seek(0)

        modern_tables = extract_tables(
            modern_pdf
        )

        # ==========================================
        # Save in Session State
        # ==========================================

        st.session_state["legacy_text"] = legacy_text
        st.session_state["modern_text"] = modern_text

        st.session_state["legacy_tables"] = legacy_tables
        st.session_state["modern_tables"] = modern_tables

        st.session_state["processed"] = True

        # ==========================================
        # Summaries
        # ==========================================

        legacy_summary = summary_agent.summarize(
            legacy_text
        )

        modern_summary = summary_agent.summarize(
            modern_text
        )

        st.session_state["legacy_summary"] = legacy_summary
        st.session_state["modern_summary"] = modern_summary


# ==================================================
# Display Results
# ==================================================

if st.session_state["processed"]:

    summary_agent = SummarizationAgent()

    # ==========================================
    # Legacy Display
    # ==========================================

    st.header("📘 Legacy Document")

    st.subheader("Summary")

    st.write(
        st.session_state["legacy_summary"]
    )

    st.subheader("Extracted Text")

    st.text_area(
        "Legacy Text",
        value=st.session_state["legacy_text"][:5000],
        height=300
    )

    st.subheader("Extracted Tables")

    if st.session_state["legacy_tables"]:

        for index, table_info in enumerate(
            st.session_state["legacy_tables"],
            start=1
        ):

            st.write(
                f"Table {index} | Page {table_info['page']}"
            )

            st.dataframe(
                table_info["table"]
            )

    else:

        st.info(
            "No tables found in Legacy PDF."
        )

    # ==========================================
    # Modern Display
    # ==========================================

    st.header("📗 Modern Document")

    st.subheader("Summary")

    st.write(
        st.session_state["modern_summary"]
    )

    st.subheader("Extracted Text")

    st.text_area(
        "Modern Text",
        value=st.session_state["modern_text"][:5000],
        height=300
    )

    st.subheader("Extracted Tables")

    if st.session_state["modern_tables"]:

        for index, table_info in enumerate(
            st.session_state["modern_tables"],
            start=1
        ):

            st.write(
                f"Table {index} | Page {table_info['page']}"
            )

            st.dataframe(
                table_info["table"]
            )

    else:

        st.info(
            "No tables found in Modern PDF."
        )

    # ==========================================
    # Comparison
    # ==========================================

    st.header("📊 Document Differences")

    differences = compare_documents(
        st.session_state["legacy_text"],
        st.session_state["modern_text"]
    )

    st.text_area(
        "Detected Differences",
        value=differences,
        height=400
    )

    # ==========================================
    # Impact Analysis
    # ==========================================

    impact_agent = ImpactAgent()

    impact_report = impact_agent.analyze(
        differences
    )

    st.header("⚠️ Impact Analysis")

    st.write(
        impact_report
    )

    # ==========================================
    # Question Answering Section
    # ==========================================

    st.header("❓ Ask Questions About Policies")

    user_question = st.text_input(
        "Ask a question about the uploaded documents"
    )

    if st.button("Get Answer"):

        if user_question.strip():

            answer = summary_agent.answer_question(
                st.session_state["legacy_text"],
                st.session_state["modern_text"],
                user_question
            )

            st.subheader("Answer")

            st.write(
                answer
            )

        else:

            st.warning(
                "Please enter a question."
            )