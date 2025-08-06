# from langchain_openai import ChatOpenAI
# from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
# from dotenv import load_dotenv 

# load_dotenv()
# model = ChatOpenAI()

# chat_history = [
#     SystemMessage(content="You are a helpful AI assistant"),
# ]



# while True:  #infinite loop to keep the program running
#     user_input = input('You: ')
#     chat_history.append(HumanMessage(Content = user_input))
#     if user_input == 'exit':
#         break
#     result = model.invoke(AIMessage(chat_history))
#     chat_history.append(result.content)
#     print("AI: ", result.content)  # Display the chatbot's response

# print(chat_history)  # Print the entire chat history after exiting

from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI 
chat_history = [
    SystemMessage(content='You are a helpful AI assistant')
]

while True:
    user_input = input('You: ')
    chat_history.append(HumanMessage(content=user_input))
    if user_input == 'exit':
        break
    result = model.invoke(chat_history)
    chat_history.append(AIMessage(content=result.content))
    print("AI: ",result.content)

print(chat_history)