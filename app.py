
import streamlit as st
from chains.pipeline import run_pipeline


# PAGE CONFIGURATION
st.set_page_config(
    page_title="Multi-Agent Research AI",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)


# DARK THEME CSS
st.markdown("""
<style>

.stApp {
    background-color: #0b0f19;
    color: #ffffff;
}

[data-testid="stSidebar"] {
    background-color: #111827;
    border-right: 1px solid #263244;
}

.main-title {
    font-size: 32px;
    font-weight: 700;
    color: #ffffff;
}

.subtitle {
    color: #9ca3af;
    font-size: 15px;
}

.stChatMessage {
    background-color: #151e2e;
    border: 1px solid #263244;
    border-radius: 12px;
    padding: 15px;
}

.stChatInput textarea {
    background-color: #151e2e !important;
    color: white !important;
}

.stButton button {
    background-color: #2563eb;
    color: white;
    border-radius: 8px;
    border: none;
    width: 100%;
}

.stButton button:hover {
    background-color: #1d4ed8;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# SESSION STATE
if "messages" not in st.session_state:
    st.session_state.messages = []


# SIDEBAR
with st.sidebar:

    st.markdown("# 🤖 Research AI")

    st.caption("Multi-Agent Research System")

    st.divider()

    if st.button("＋ New Research"):

        st.session_state.messages = []
        st.rerun()

    st.divider()

    st.markdown("### 🧠 AI Agents")

    st.markdown("""
    - 🔎 Research Agent
    - 📊 Analysis Agent
    """)

    st.divider()

    st.markdown("### 🛠️ Tools")

    st.markdown("""
    - Tavily Search
    - BeautifulSoup Scraper
    - Gemini AI
    """)

    st.divider()

    if st.button("🗑️ Clear Chat"):

        st.session_state.messages = []
        st.rerun()

    st.caption("Powered by Gemini + LangChain")


# MAIN PAGE
st.markdown(
    '<div class="main-title">Multi-Agent Research Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Research, analyze and generate intelligent reports using AI agents.</div>',
    unsafe_allow_html=True
)

st.divider()


# WELCOME MESSAGE
if not st.session_state.messages:

    st.markdown("### 👋 Welcome to Research AI!")

    st.markdown(
        "Enter a topic below and let your AI agents research it."
    )

    st.markdown("#### Try these research topics:")

    suggestions = [
        "What is Generative AI?",
        "Latest developments in Artificial Intelligence",
        "How is AI used in healthcare?",
        "Explain Multi-Agent AI systems"
    ]

    for suggestion in suggestions:
        st.markdown(f"- {suggestion}")


# DISPLAY CHAT HISTORY
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# CHAT INPUT
user_query = st.chat_input(
    "Ask anything... Start your research"
)


# PROCESS USER QUERY
if user_query:

    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_query
    })

    with st.chat_message("user"):
        st.markdown(user_query)

    # Generate AI response
    with st.chat_message("assistant"):

        try:

            with st.spinner(
                "🔎 Research Agent and Analysis Agent are working..."
            ):

                response = run_pipeline(user_query)

            st.markdown(response)

            st.session_state.messages.append({
                "role": "assistant",
                "content": response
            })

        except Exception as e:

            error_message = f"Error: {str(e)}"

            st.error(error_message)

            st.session_state.messages.append({
                "role": "assistant",
                "content": error_message
            })
