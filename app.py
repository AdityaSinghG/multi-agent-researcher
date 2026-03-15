import streamlit as st
from crew import run_crew
import time

st.set_page_config(
    page_title="Multi-Agent Research System",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Multi-Agent Research System")
st.markdown("Three AI agents collaborate to research, write, and refine reports on any topic.")

# Sidebar
with st.sidebar:
    st.header("🧠 How it works")
    st.markdown("""
    **Agent Pipeline:**
    
    1. 🔍 **Researcher**  
    Searches the web for current information
    
    2. ✍️ **Writer**  
    Drafts a structured report
    
    3. 🎯 **Critic**  
    Reviews and scores the report
    
    4. 🔄 **Writer (Revision)**  
    Rewrites based on feedback
    """)
    st.divider()
    st.markdown("**Built with:** CrewAI · Groq · Tavily · Streamlit")

# Main input
topic = st.text_input(
    "Enter a research topic:",
    placeholder="e.g. Future of Quantum Computing",
    max_chars=100
)

run_button = st.button("🚀 Run Research", type="primary", disabled=not topic)

if run_button and topic:
    st.divider()

    # Progress display
    progress_container = st.container()
    with progress_container:
        st.subheader("⚙️ Agent Progress")
        status1 = st.status("🔍 Researcher — Searching the web...", state="running")
        status2 = st.status("✍️ Writer — Waiting...", state="complete")
        status3 = st.status("🎯 Critic — Waiting...", state="complete")
        status4 = st.status("🔄 Writer — Revision waiting...", state="complete")

    result_placeholder = st.empty()

    try:
        with st.spinner("Agents are working... this may take 2-5 minutes."):
            result = run_crew(topic)

        # Update statuses
        status1.update(label="🔍 Researcher — Done ✅", state="complete")
        status2.update(label="✍️ Writer — Done ✅", state="complete")
        status3.update(label="🎯 Critic — Done ✅", state="complete")
        status4.update(label="🔄 Writer Revision — Done ✅", state="complete")

        st.divider()
        st.subheader("📄 Final Report")
        st.markdown(str(result))

        # Download button
        st.download_button(
            label="⬇️ Download Report",
            data=str(result),
            file_name=f"report_{topic[:30].replace(' ', '_')}.txt",
            mime="text/plain"
        )

    except Exception as e:
        st.error(f"An error occurred: {str(e)}")
        st.info("This is usually a rate limit issue. Wait 1 minute and try again.")