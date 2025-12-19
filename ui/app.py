import streamlit as st
import requests

# Page config (looks clean like ChatGPT)
st.set_page_config(
    page_title="GitaGPT",
    page_icon="🕉️",
    layout="centered"
)

st.title("🕉️ GitaGPT")
st.caption("Bhagavad Gita–grounded guidance, spoken by Lord Krishna")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
user_input = st.chat_input("Ask your question, O seeker...")

if user_input:
    # Show user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    # Call backend API
    with st.chat_message("assistant"):
        with st.spinner("Krishna is contemplating..."):
            response = requests.post(
                "http://127.0.0.1:8000/chat",
                json={"question": user_input},
                timeout=60
            )

            answer = response.json()["answer"]
            st.markdown(answer)

    # Save assistant message
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
