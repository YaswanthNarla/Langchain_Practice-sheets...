from langchain_openai import ChatOpenAI
import streamlit as st
# Streamlit is an open-source Python framework used to build interactive 
# web applications quickly, especially for data science and machine learning projects.
#Streamlit = frontend
#LangChain = intelligent backend

# Together, they allow you to build LLM-powered interactive apps with simple Python code.

from dotenv import load_dotenv

load_dotenv()
st.header("Research Tool")

user_input = st.text_input('Enter the prompt')
#static Prompt
if st.button('Summarize'):
    model = ChatOpenAI(model_name="gpt-3.5-turbo", temperature=0)
    result = model.invoke(user_input) #static prompt
    st.write(result.content)

    # if WE want to use dynamic prompt 
    # Prepare the prompt template and use that prompt according to our use.