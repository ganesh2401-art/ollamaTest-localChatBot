import streamlit as st
import os
import json
import hashlib
import uuid
import requests
from datetime import datetime
from langchain.vectorstores import FAISS
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.docstore.document import Document

# Add Ollama configuration
OLLAMA_BASE_URL = "http://localhost:11434"
OLLAMA_MODEL = "qwen"

st.set_page_config(page_title="Qwen AI Chat Advanced", layout="wide")

# --- Basic Auth Utilities ---
USER_DATA_FILE = "users.json"
CHAT_HISTORY_DIR = "chat_history"
MEMORY_DIR = "memory_store"
os.makedirs(CHAT_HISTORY_DIR, exist_ok=True)
os.makedirs(MEMORY_DIR, exist_ok=True)

# --- Embedding setup ---
embedding_model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

# --- Vector Memory Handling ---
def get_faiss_index(username):
    # Ensure the embedding model is loaded correctly
    embedding_model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    
    # Load chat history for the user
    user_chat_history = load_chat_history(username)

    # If the user has no chat history, create an index with a dummy text
    if not user_chat_history:
        dummy_text = ["This is a placeholder text to initialize the FAISS index."]
        index = FAISS.from_texts(dummy_text, embedding_model)
        return index

    # Extract the text content from user chat history
    documents = [msg["content"] for msg in user_chat_history]

    # Create and return a FAISS index from documents
    return FAISS.from_texts(documents, embedding_model)

def update_memory(username, text):
    index = get_faiss_index(username)
    doc = Document(page_content=text)
    index.add_documents([doc])
    index.save_local(os.path.join(MEMORY_DIR, username))

def memory_search(username, query):
    faiss_index = get_faiss_index(username)
    
    # Check if FAISS index was returned successfully
    if faiss_index is None:
        return []

    # Get search results
    results = faiss_index.similarity_search(query, k=3)
    
    # Filter out the dummy text and extract page_content
    filtered_results = [
        doc.page_content for doc in results 
        if doc.page_content != "This is a placeholder text to initialize the FAISS index."
    ]
    
    return filtered_results

def load_users():
    if os.path.exists(USER_DATA_FILE):
        with open(USER_DATA_FILE, "r") as f:
            return json.load(f)
    return {}

def save_users(users):
    with open(USER_DATA_FILE, "w") as f:
        json.dump(users, f, indent=2)

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def register_user(username, password):
    users = load_users()
    if username in users:
        return False, "Username already exists."
    users[username] = hash_password(password)
    save_users(users)
    return True, "User registered successfully."

def authenticate_user(username, password):
    users = load_users()
    return users.get(username) == hash_password(password)

def save_chat_history(username, chat):
    with open(os.path.join(CHAT_HISTORY_DIR, f"{username}.json"), "w") as f:
        json.dump(chat, f, indent=2)

def load_chat_history(username):
    file_path = os.path.join(CHAT_HISTORY_DIR, f"{username}.json")
    if os.path.exists(file_path):
        with open(file_path, "r") as f:
            chat = json.load(f)
            print(f"Loaded chat history for {username}: {chat}")
            return chat
    return []

def generate_ollama_response(prompt):
    try:
        response = requests.post(
            f"{OLLAMA_BASE_URL}/api/generate",
            json={
                "model": OLLAMA_MODEL,
                "prompt": prompt,
                "stream": False
            }
        )
        if response.status_code == 200:
            return response.json()["response"]
        return "Sorry, I couldn't generate a response at this time."
    except Exception as e:
        return f"Error generating response: {str(e)}"

# --- App Start ---
st.title("🧠 Qwen AI Chat with Memory & Tools")

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False
if "username" not in st.session_state:
    st.session_state.username = ""

# Login/Register Form
if not st.session_state.authenticated:
    tabs = st.tabs(["Login", "Register"])  # Create tabs and store in single variable

    with tabs[0]:   # Login tab
        login_username = st.text_input("Username", key="login_user")
        login_password = st.text_input("Password", type="password", key="login_pass")
        if st.button("Login"):
            if authenticate_user(login_username, login_password):
                st.session_state.authenticated = True
                st.session_state.username = login_username
                st.success("Login successful!")
                st.rerun()
            else:
                st.error("Invalid username or password.")

    with tabs[1]:   # Register tab
        reg_username = st.text_input("New Username", key="reg_user")
        reg_password = st.text_input("New Password", type="password", key="reg_pass")
        if st.button("Register"):
            success, message = register_user(reg_username, reg_password)
            if success:
                st.success(message)
            else:
                st.error(message)
else:
    st.sidebar.markdown(f"👤 Logged in as: `{st.session_state.username}`")
    if st.sidebar.button("Logout"):
        st.session_state.authenticated = False
        st.session_state.username = ""
        st.session_state.messages = []
        st.rerun()

    # Initialize chat session
if "messages" not in st.session_state:
    st.session_state.messages = load_chat_history(st.session_state.username)

st.session_state.chat_input = st.chat_input("Ask something...")

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if st.session_state.chat_input:
    user_msg = st.session_state.chat_input
    st.session_state.messages.append({"role": "user", "content": user_msg})

    with st.chat_message("user"):
        st.markdown(user_msg)

    # Perform memory search and fetch relevant context
    context_snippets = memory_search(st.session_state.username, user_msg)

    # Combine the context snippets with the user input for the assistant's response
    if context_snippets:
        context = "\n".join(context_snippets)
        bot_response = f"🔧 [Bot is considering the following context]:\n{context}\n\n{user_msg}"
    else:
        # Generate new response using Ollama when no context is available
        ollama_response = generate_ollama_response(user_msg)
        bot_response = f"🤖 [New response generated]:\n{ollama_response}"

    with st.chat_message("assistant"):
        st.markdown(bot_response)

    # Update memory with the new response
    update_memory(st.session_state.username, bot_response)

    st.session_state.messages.append({"role": "assistant", "content": bot_response})

    save_chat_history(st.session_state.username, st.session_state.messages)
