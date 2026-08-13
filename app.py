import streamlit as st
from chatbot import chain

st.set_page_config(
    page_title="My AI Chatbot",
    page_icon="🤖"
)

st.title("🤖 My AI Chatbot")
st.caption("Powered by Gemini + LangChain")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_input = st.chat_input("Ask me anything...")

if user_input:
    st.chat_message("user").markdown(user_input)

    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("assistant"):
        answer = chain.invoke({
            "question": user_input
        })

        st.markdown(answer)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer
        }
    )