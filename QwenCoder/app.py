import streamlit as st
import requests
import json

st.set_page_config(page_title="Qwen2.5-Coder Chat", layout="wide")

st.title("💬 Qwen2.5-Coder Chat (Ollama)")

# Sidebar
st.sidebar.title("Model Settings")
model = st.sidebar.text_input("Model Name", "qwen2.5-coder:7b")

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display messages
for msg in st.session_state.messages:
    if msg["role"] == "user":
        with st.chat_message("user"):
            st.markdown(msg["content"])
    else:
        with st.chat_message("assistant"):
            st.markdown(msg["content"])

# Input box
prompt = st.chat_input("Ask your coding question...")

if prompt:
    # Display user message
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Send to Ollama
    response_text = ""
    with st.chat_message("assistant"):
        msg_box = st.empty()
        url = "http://localhost:11434/api/generate"
        payload = {
            "model": model,
            "prompt": prompt,
            "stream": True
        }
        response = requests.post(url, json=payload, stream=True)

        for line in response.iter_lines():
            if line:
                data = json.loads(line.decode("utf-8"))
                token = data.get("response", "")
                response_text += token
                msg_box.markdown(response_text)

    # Save assistant message
    st.session_state.messages.append({"role": "assistant", "content": response_text})
