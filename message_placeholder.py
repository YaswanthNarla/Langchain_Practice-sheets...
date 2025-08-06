from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder

# How Message place holders works:

# 1. Create a ChatPromptTemplate with a MessagesPlaceholder
# 2. Use the invoke method to fill in the placeholder with a list of messages(load chat History)
# 3. The invoke method returns a ChatPromptTemplate with the messages filled
# 4. You can then use this template to generate a chat prompt(Create prompt).

# chat template 
chat_template = ChatPromptTemplate([
    ('system', 'You are a helpful Customer Support Assistant'),
    MessagesPlaceholder(variable_name='chat_history'),
    ('human', '{query}')
])

# load chat history
chat_history = []
with open('chat_history.txt', 'r') as file:
    chat_history.extend(file.readlines())

print("Chat History:", chat_history)

# create a prompt
prompt = chat_template.invoke({
    'chat_history': chat_history,
    'query':'Where is my refumd.'
})
print("Generated Prompt:", prompt)