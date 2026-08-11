from dotenv import load_dotenv
import streamlit as st
from langchain_groq import ChatGroq

# Load environment variables from .env file
load_dotenv()

# streamlit page steup

st.set_page_config(
    page_title="💬 Chatbot",
    page_icon="💬",
    layout="centered",
)
st.title("💬 Generative AI Chatbot")

#intiate chat history
#chat_history = []
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
    
    #show chat history
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# llm initialization
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.7,
    #max_tokens=1024,
)

#input box for user prompt
user_prompt = st.chat_input(" Ask chatbot   ...")

if user_prompt:
    #display user prompt in chat message container
    st.chat_message("user").markdown(user_prompt)

    #append user prompt to chat history
    st.session_state.chat_history.append({"role": "user", "content": user_prompt})

    #get response from llm
    response = llm.invoke(input = [{"role": "system", "content": "You are a helpful assistant."}, *st.session_state.chat_history]
    )
    
    assistant_response = response.content
    st.session_state.chat_history.append({"role": "assistant", "content": assistant_response})
    with st.chat_message("assistant"):
        st.markdown(assistant_response)
    
    