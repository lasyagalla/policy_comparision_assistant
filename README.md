## Main Idea

The Policy Comparison Assistant helps compliance and business teams compare a legacy policy document with a modernized version. Instead of manually reviewing hundreds of lines, the system automatically extracts content, summarizes both documents, identifies differences, and explains the business/compliance impact of the changes using AI.

## Tech Stack

* Python as the backend language
* Streamlit for the user interface
* pdfplumber for PDF text and table extraction
* difflib for document comparison
* GitHub Models API (GPT-4.1) for AI-powered analysis
* python-dotenv for secure token management

## Implementation Flow

1. User uploads Legacy and Modern PDF documents.
2. Text and tables are extracted from both PDFs.
3. GPT-4.1 generates summaries for both documents.
4. A comparison engine identifies differences between the documents.
5. An Impact Analysis Agent sends the detected changes to GPT-4.1.
6. GPT-4.1 explains business impact, compliance impact, and risk implications.
7. Users can ask questions about the uploaded documents.
8. The system answers based on both policy versions and explains changes contextually.
