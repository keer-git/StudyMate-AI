
import streamlit as st
from google import genai
from dotenv import load_dotenv
from pypdf import PdfReader
import os

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

st.set_page_config(
    page_title="StudyMate AI",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    :root {
        --ink: #172033;
        --muted: #68738a;
        --line: #e8ecf5;
        --purple: #7257d9;
        --purple-dark: #5d43c3;
        --lavender: #f4f1ff;
        --cream: #fffaf3;
    }

    .stApp {
        background:
            radial-gradient(circle at 88% 2%, rgba(126, 91, 239, 0.12), transparent 20rem),
            linear-gradient(180deg, #fbfbfe 0%, #f7f8fc 100%);
        color: var(--ink);
    }

    [data-testid="stHeader"] {
        background: transparent;
    }

    .block-container {
        max-width: 1180px;
        padding-top: 2.25rem;
        padding-bottom: 4rem;
    }

    .hero {
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 1.45rem 1.55rem;
        margin-bottom: 1.35rem;
        border: 1px solid rgba(114, 87, 217, 0.12);
        border-radius: 24px;
        background: linear-gradient(135deg, #ffffff 0%, #f7f4ff 100%);
        box-shadow: 0 14px 40px rgba(70, 55, 120, 0.07);
    }

    .brand {
        display: flex;
        align-items: center;
        gap: 0.85rem;
    }

    .brand-mark {
        display: grid;
        place-items: center;
        width: 52px;
        height: 52px;
        border-radius: 16px;
        background: linear-gradient(145deg, #8068df, #5d43c3);
        color: white;
        font-size: 1.55rem;
        box-shadow: 0 10px 24px rgba(114, 87, 217, 0.28);
    }

    .brand-title {
        margin: 0;
        font-size: 1.55rem;
        font-weight: 800;
        letter-spacing: -0.035em;
    }

    .brand-subtitle {
        margin: 0.15rem 0 0;
        color: var(--muted);
        font-size: 0.92rem;
    }

    .status-pill {
        display: inline-flex;
        align-items: center;
        gap: 0.45rem;
        padding: 0.55rem 0.8rem;
        border-radius: 999px;
        background: #edf8f2;
        color: #26734a;
        border: 1px solid #d7eee2;
        font-size: 0.82rem;
        font-weight: 700;
    }

    .status-dot {
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background: #43a86d;
    }

    [data-testid="stFileUploader"] section {
        min-height: 220px;
        display: flex;
        align-items: center;
        justify-content: center;
        border: 1.5px dashed #c9c2e8;
        border-radius: 18px;
        background: var(--lavender);
    }

    [data-testid="stFileUploader"] section:hover {
        border-color: var(--purple);
        background: #f1edff;
    }

    [data-testid="stFileUploader"] [data-testid="stMarkdownContainer"] p {
        text-align: center;
    }

    [data-testid="stTextInput"] input {
        min-height: 48px;
        border: 1px solid #dde2ef;
        border-radius: 13px;
        background: #ffffff;
        box-shadow: 0 4px 16px rgba(30, 40, 70, 0.025);
    }

    [data-testid="stTextInput"] input:focus {
        border-color: var(--purple);
        box-shadow: 0 0 0 3px rgba(114, 87, 217, 0.10);
    }

    .stButton > button {
        min-height: 48px;
        width: 100%;
        border: 0;
        border-radius: 13px;
        background: linear-gradient(135deg, #8068df, #6247c5);
        color: #ffffff;
        font-weight: 750;
        box-shadow: 0 10px 22px rgba(114, 87, 217, 0.22);
        transition: 0.18s ease;
    }

    .stButton > button:hover {
        transform: translateY(-1px);
        box-shadow: 0 14px 26px rgba(114, 87, 217, 0.28);
        color: #ffffff;
    }

    .panel {
        height: 100%;
        padding: 1.35rem;
        border: 1px solid var(--line);
        border-radius: 20px;
        background: rgba(255, 255, 255, 0.92);
        box-shadow: 0 12px 34px rgba(38, 45, 77, 0.055);
    }

    .panel-title {
        display: flex;
        align-items: center;
        gap: 0.55rem;
        margin: 0 0 1rem;
        font-size: 1.05rem;
        font-weight: 800;
        letter-spacing: -0.01em;
    }

    .step-number {
        display: grid;
        place-items: center;
        width: 28px;
        height: 28px;
        border-radius: 9px;
        background: var(--lavender);
        color: var(--purple-dark);
        font-size: 0.82rem;
        font-weight: 800;
    }

    .answer-card {
        margin-top: 1.25rem;
        padding: 1.5rem;
        border: 1px solid var(--line);
        border-left: 4px solid var(--purple);
        border-radius: 18px;
        background: #ffffff;
        box-shadow: 0 12px 34px rgba(38, 45, 77, 0.055);
    }

    [data-testid="stExpander"] {
        border: 1px solid var(--line);
        border-radius: 12px;
        background: #ffffff;
    }

    [data-testid="stAlert"] {
        border-radius: 12px;
    }

    hr {
        margin: 1.25rem 0;
        border-color: var(--line);
    }

    @media (max-width: 700px) {
        .block-container {
            padding-top: 1rem;
        }

        .hero {
            align-items: flex-start;
            gap: 1rem;
        }

        .status-pill {
            display: none;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero">
        <div class="brand">
            <div class="brand-mark">📚</div>
            <div>
                <p class="brand-title">StudyMate AI</p>
                <p class="brand-subtitle">Turn your study PDFs into clear, exam-ready answers</p>
            </div>
        </div>
        <div class="status-pill"><span class="status-dot"></span> AI Assistant Ready</div>
    </div>
    """,
    unsafe_allow_html=True,
)

if not api_key:
    st.error("API key not found. Add GEMINI_API_KEY to your `.env` file, then refresh the app.")
    st.stop()

client = genai.Client(api_key=api_key)

left, right = st.columns([1.05, 1.95], gap="large")

document_text = ""
uploaded_file = None

with left:
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown('<p class="panel-title"><span class="step-number">1</span> Upload study material</p>', unsafe_allow_html=True)

    uploaded_file = st.file_uploader(
        "Choose a PDF",
        type=["pdf"],
        help="Upload a PDF containing the content you want to study",
    )

    if uploaded_file:
        reader = PdfReader(uploaded_file)

        for page in reader.pages:
            text = page.extract_text()
            if text:
                document_text += text + "\n"

        st.success(f"Loaded `{uploaded_file.name}`")
        st.caption(f"{len(reader.pages)} page{'s' if len(reader.pages) != 1 else ''} · {len(document_text):,} characters extracted")

        with st.expander("Preview extracted text"):
            st.write(document_text[:5000] if document_text.strip() else "No text could be extracted.")

    st.markdown("</div>", unsafe_allow_html=True)

with right:
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown('<p class="panel-title"><span class="step-number">2</span> Ask a question</p>', unsafe_allow_html=True)

    question = st.text_input(
        "Question",
        placeholder="e.g. Summarize the key concepts for my exam",
        label_visibility="collapsed",
    )

    generate = st.button("✨ Generate Answer", type="primary")
    st.caption("Answers are grounded only in the document you upload.")
    st.markdown("</div>", unsafe_allow_html=True)

if generate:
    if not uploaded_file:
        st.warning("Please upload a PDF first.")
    elif not question.strip():
        st.warning("Please enter a question.")
    elif not document_text.strip():
        st.error("Could not extract readable text from this PDF.")
    else:
        prompt = f"""
        You are StudyMate AI, an intelligent study assistant.

        Answer the question using only the given document.

        Instructions:
        1. Explain in simple language.
        2. Use clear headings and bullet points.
        3. Give an exam-friendly answer.
        4. Do not invent information.
        5. If the answer is not present in the document, clearly say so.

        DOCUMENT:
        {document_text[:30000]}

        QUESTION:
        {question}

        ANSWER:
        """

        with st.spinner("Reading the document and preparing your answer..."):
            try:
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt,
                )

                st.markdown('<div class="answer-card">', unsafe_allow_html=True)
                st.markdown("### 📖 StudyMate Answer")
                st.write(response.text)
                st.markdown("</div>", unsafe_allow_html=True)
            except Exception as e:
                st.error("The answer could not be generated.")
                st.caption(str(e))
