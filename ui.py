import streamlit as st
from agent import ResearchAgent
from agent_v2 import ResearchAgentV2
from agent_v3 import ResearchAgentV3
from utils import logger

st.set_page_config(page_title="AI Research Agents", page_icon="🤖", layout="wide")

st.title("🤖 AI Research Agents")
st.markdown("Choose an agent and enter your research question to get started.")

# Agent selection
agent_options = {
    "Agent V1 (Planning + Search + Summarize)": "v1",
    "Agent V2 (Autonomous with Thinking)": "v2",
    "Agent V3 (Tool-based Reasoning)": "v3"
}

selected_agent = st.selectbox("Select Agent:", list(agent_options.keys()))

# Query input
query = st.text_input("Research Question:", placeholder="e.g., What are the latest trends in AI agents for 2026?")

# Run button
if st.button("Run Research", type="primary"):
    if not query.strip():
        st.error("Please enter a research question.")
    else:
        with st.spinner("Running research... This may take a few minutes."):
            try:
                if agent_options[selected_agent] == "v1":
                    agent = ResearchAgent()
                elif agent_options[selected_agent] == "v2":
                    agent = ResearchAgentV2()
                elif agent_options[selected_agent] == "v3":
                    agent = ResearchAgentV3()

                logger.info(f"UI: Running {selected_agent} for query: {query}")
                result = agent.run(query)

                st.success("Research completed!")
                st.subheader("Final Answer:")
                st.markdown(result)

            except Exception as e:
                logger.error(f"UI Error: {e}")
                st.error(f"An error occurred: {str(e)}")

# Sidebar with info
st.sidebar.header("About")
st.sidebar.markdown("""
This app demonstrates three different AI research agents:

- **V1**: Traditional approach with planning, searching, and summarizing.
- **V2**: Autonomous agent that thinks and decides actions iteratively.
- **V3**: Advanced tool-based agent with structured reasoning.

All agents use OpenRouter API for AI capabilities and DuckDuckGo for web search.
""")

st.sidebar.header("Configuration")
st.sidebar.code("""
Make sure to set OPENROUTER_API_KEY in your .env file.
Check config.yaml for settings.
""")

st.sidebar.header("Logs")
st.sidebar.markdown("Check `logs/agent.log` for detailed execution logs.")