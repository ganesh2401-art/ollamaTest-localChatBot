import streamlit as st
import requests
import json
import base64
import re
import time

st.set_page_config(page_title="Qwen2.5-Coder Pro Chat", layout="wide")
st.title("🚀 Qwen2.5-Coder Chat with AI Memory & File Analysis")

# Sidebar config
st.sidebar.title("Settings")
model = st.sidebar.text_input("Model Name", "qwen2.5-coder:7b")
context_limit = st.sidebar.slider("Chat memory (turns)", 1, 20, 6)

# File upload
uploaded_files = st.sidebar.file_uploader("📂 Upload Code/Text Files", type=["py", "txt"], accept_multiple_files=True)

# Buttons
col1, col2 = st.sidebar.columns(2)
if col1.button("🧹 Clear Chat"):
    st.session_state.messages = []

if col2.button("⬇️ Export Chat"):
    chat_log = ""
    for msg in st.session_state.get("messages", []):
        role = "You" if msg["role"] == "user" else "Qwen"
        chat_log += f"{role}:\n{msg['content']}\n\n"
    b64 = base64.b64encode(chat_log.encode()).decode()
    download_link = f'<a href="data:file/txt;base64,{b64}" download="chat_history.txt">Download chat</a>'
    st.sidebar.markdown(download_link, unsafe_allow_html=True)

# Initialize session memory
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display messages
def render_markdown(text):
    code_blocks = re.findall(r"```(?:\w*\n)?(.*?)```", text, re.DOTALL)
    parts = re.split(r"```(?:\w*\n)?(?:.*?)```", text, flags=re.DOTALL)
    for i, part in enumerate(parts):
        if part.strip():
            st.markdown(part)
        if i < len(code_blocks):
            st.code(code_blocks[i], language="python")

# Show chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        render_markdown(msg["content"])

# File summary via AI
def summarize_files_with_ai(file_contents):
    prompt = "Summarize the following code files for reference:\n\n"
    for f in file_contents:
        prompt += f"Filename: {f['name']}\nContent:\n{f['content']}\n\n"
    payload = {"model": model, "prompt": prompt, "stream": False}
    res = requests.post("http://localhost:11434/api/generate", json=payload)
    return res.json()["response"]

file_data = []
file_summary_text = ""

if uploaded_files:
    for file in uploaded_files:
        content = file.read().decode("utf-8")
        file_data.append({"name": file.name, "content": content})
    with st.spinner("Summarizing uploaded files using Qwen..."):
        file_summary_text = summarize_files_with_ai(file_data)
    st.sidebar.success("Files summarized!")

# User input
prompt = st.chat_input("Ask your coding or file-related question...")

if prompt:
    st.chat_message("user").markdown(prompt)
    user_message = prompt

    if file_summary_text:
        user_message += f"\n\nFiles uploaded:\n{file_summary_text}"

    st.session_state.messages.append({"role": "user", "content": user_message})

    # Create memory context
    memory_prompt = ""
    for msg in st.session_state.messages[-context_limit * 2:]:
        prefix = "User" if msg["role"] == "user" else "Assistant"
        memory_prompt += f"{prefix}: {msg['content']}\n"
    memory_prompt += "Assistant:"

    # Send to Qwen (Ollama)
    response_text = ""
    with st.chat_message("assistant"):
        msg_box = st.empty()
        token_counter = st.empty()
        url = "http://localhost:11434/api/generate"
        payload = {"model": model, "prompt": memory_prompt, "stream": True}
        response = requests.post(url, json=payload, stream=True)

        token_count = 0
        for line in response.iter_lines():
            if line:
                data = json.loads(line.decode("utf-8"))
                token = data.get("response", "")
                response_text += token
                token_count += 1
                msg_box.markdown(response_text)
                token_counter.caption(f"🧮 Tokens received: {token_count}")

    st.session_state.messages.append({"role": "assistant", "content": response_text})
