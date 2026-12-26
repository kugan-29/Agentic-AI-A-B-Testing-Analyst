import os
import streamlit as st

try:
    os.environ["GROQ_API_KEY"] = st.secrets["GROQ_API_KEY"]
except Exception:
    pass  # local-la .env use aagum

from agent import agent

st.title("Agentic AI A/B Testing Analyst")
question = st.text_input("Question",
    "Should we move the gate from level 30 to level 40?")

if st.button("Run analysis"):
    with st.spinner("Agent is investigating..."):
        result = agent.invoke({"messages": [("user", question)]})
    st.session_state.messages = result["messages"]
    st.session_state.pop("approval", None)

if "messages" in st.session_state:
    msgs = st.session_state.messages
    st.subheader("Agent steps")
    for m in msgs:
        if m.type == "tool":
            with st.expander(m.name):
                st.code(m.content)

    st.subheader("Recommendation")
    st.write(msgs[-1].content)

    col1, col2 = st.columns(2)
    if col1.button("Approve"):
        st.session_state.approval = "Approved"
    if col2.button("Reject"):
        st.session_state.approval = "Rejected"

    if "approval" in st.session_state:
        st.success(st.session_state.approval)
        st.download_button("Download report",
            msgs[-1].content + "\n\nHuman decision: " + st.session_state.approval,
            "report.txt")