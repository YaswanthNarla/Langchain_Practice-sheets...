

# #
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_core.messages import SystemMessage, HumanMessage

# chat_template = ChatPromptTemplate([
#     SystemMessage(content="You are a helpful {domain} assistant"),
#     HumanMessage(content= "Explain in simple terms, what is {topic}?")
# ]) 

# prompt = chat_template.invoke({'domain':"AI", 'topic':"LangChain"})

# print(prompt)

# Its output will be like this:
# # Output : messages=[SystemMessage(content='You are a helpful {domain} assistant',
# # additional_kwargs={}, response_metadata={}), HumanMessage(content='Explain in simple terms, what is {topic}?', additional_kwargs={}, response_metadata={})]

# this is how we can create dynamic chatprompt template using langchain_core
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import SystemMessage, HumanMessage

chat_template = ChatPromptTemplate([
    ('system','you are a helpful {domain} assistant'),
    ('human', 'Explain in simple terms, what is {topic}?')
]) 

prompt = chat_template.invoke({'domain':"AI", 'topic':"LangChain"})

print(prompt)