import streamlit as st
from ai_engine import generate_response, ollama_status

st.set_page_config(page_title="Open AI for Everyone", page_icon="🌎", layout="centered")

st.title("🌎 Open AI for Everyone")
st.caption("Community AI Innovation Lab · Guayaquil & Esmeraldas, Ecuador")
st.write("An open-source learning assistant for families, young people and local entrepreneurs.")

with st.sidebar:
    st.header("About this prototype")
    st.write("This early MVP connects to an open-weight language model running locally through Ollama.")
    st.write("No conversation is intentionally stored by this application.")
    st.divider()
    model = st.text_input("Ollama model", value="qwen2.5:3b")
    status = ollama_status()
    st.write("Model service:", "🟢 Connected" if status else "🟠 Not detected")
    st.caption("Start Ollama and pull the selected model to enable live answers.")

audience = st.selectbox(
    "What would you like help with?",
    ["Learn about AI", "Develop a small business idea", "Create business content",
     "Explore open-source tools", "Plan a community learning activity"]
)

prompt = st.text_area(
    "Write your question",
    placeholder="Example: I want to start a small homemade food business. Help me identify my first steps.",
    height=130
)

if st.button("Generate answer", type="primary", use_container_width=True):
    if not prompt.strip():
        st.warning("Please enter a question.")
    else:
        with st.spinner("Preparing your answer..."):
            answer, live = generate_response(prompt, audience, model)
        if live:
            st.success("Answer generated with your local open-weight model.")
        else:
            st.info("Demo mode: Ollama was not available. This is a sample response, not an AI-generated answer.")
        st.markdown(answer)

st.divider()
st.caption("Open-source prototype. Verify important information independently. Do not enter passwords, financial account details, or sensitive personal data.")
