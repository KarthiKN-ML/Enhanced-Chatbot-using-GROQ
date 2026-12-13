import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
import os
from dotenv import load_dotenv

load_dotenv()

#Langsmith Tracking
langchain_key = os.getenv('LANGCHAIN_API_KEY')
if langchain_key:
    os.environ['LANGCHAIN_API_KEY'] = langchain_key
    os.environ['LANGCHAIN_TRACING_V2'] = "true"
    os.environ["LANGCHAIN_PROJECT"] = "Basic Q&A Chatbot with Groq_AI"
#Chat_template
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are the helpful AI assisstent. Please respond to the user queries."),
        ("user","Question:{question}")
    ]
)

def generate_response(question,api_key,model_name,temperature,max_tokens):
    llm = ChatGroq(
        api_key = api_key,
        model = model_name,
        temperature = temperature,
        max_tokens = max_tokens
    )

    parser = StrOutputParser()
    chain = prompt | llm |parser
    answer = chain.invoke({'question':question})
    return answer

#Creating Streamlit Web_app
#Title
st.title("Enhanced Q&A Chatbot With Groq_AI")

#Sidebar Settings
st.sidebar.title('Settings')
api_key = st.sidebar.text_input("Enter your Groq API Key:",type = "password")

model_name = st.sidebar.selectbox(
    "Select Model:",
    ["openai/gpt-oss-120b", "openai/gpt-oss-20b", "qwen/qwen3.8-27b"]
)

temperature = st.sidebar.slider("Temperature:",min_value=0.0,max_value=1.0,value=0.7)
max_tokens = st.sidebar.slider("Max Tokens:",min_value=10, max_value=16000,value=1024,step=200)

st.write("Go ahead ask a question")
user_input = st.text_input("USER:")

if user_input and api_key:
    reponse = generate_response(user_input,api_key,model_name, temperature,max_tokens)
    st.write(reponse)
elif user_input:
    st.warning("Please enter the Groq API Key in the sidebar")
else:
    st.write("Please provide the input!")