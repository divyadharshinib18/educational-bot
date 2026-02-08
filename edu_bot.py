import streamlit as st
from groq import Groq

# ---- CONFIG ----
GROQ_API_KEY = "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"

client = Groq(api_key=GROQ_API_KEY)

st.set_page_config(page_title="Educational Bot", page_icon="📚")

st.title("📚 Educational Assistant Bot")
st.write("Ask any academic question. I will explain it clearly.")

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
user_input = st.chat_input("Type your question here...")

if user_input:
    # Show user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are an educational assistant for college students. "
                            "Explain concepts clearly, step-by-step, using simple language and examples."
                        ),
                    },
                    {"role": "user", "content": user_input},
                ],
            )

            ai_reply = response.choices[0].message.content
            st.markdown(ai_reply)

    st.session_state.messages.append({"role": "assistant", "content": ai_reply})