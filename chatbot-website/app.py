import streamlit as st
import requests
import uuid
import json

st.set_page_config(page_title="AI Chatbot", page_icon="🤖")

st.title("AI Chatbot")

if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

prompt = st.chat_input("Type your message...")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.write(prompt)

    response = requests.post(
        "https://akshinr.app.n8n.cloud/webhook/01266b1e-99c4-48e0-bf3a-b2f094251ecc/chat",
        json={
            "sessionId": st.session_state.session_id,
            "chatInput": prompt
        }
    )

    raw = response.text

    message = ""
    for line in raw.split("\n"):
        try:
            obj = json.loads(line)
            if "content" in obj:
                message += obj["content"]
        except:
            pass

    with st.chat_message("assistant"):
        st.write(message)

    st.session_state.messages.append({"role": "assistant", "content": message})