import streamlit as st
from agent.study_agent import study_agent

st.set_page_config(page_title="Smart Study Assistant", layout="centered")

st.title("Smart Study Assistant")
st.write("Ask any technical topic and get a beginner-friendly explanation.")

topic = st.text_input("Enter a topic (e.g., Binary Search, REST API, LangGraph)")

if st.button("Explain"):
    if topic.strip():
        with st.spinner("Thinking..."):
            response = study_agent(topic)
        st.markdown("### 🤖 Agent Response")
        st.write(response)
    else:
        st.warning("Please enter a topic.")
