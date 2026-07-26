from langchain_core.messages import SystemMessage, HumanMessage, AIMessage;
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI;

# Load env file
load_dotenv();

# Chat model to be used in this file, this will only be from OpenAI since we have imported only OpenAIs chat model from langChain
llm = ChatOpenAI(model="gpt-4o") 

# chat_history will be an empty array to start with, and we will append the queries as we go through the conversation
chat_history = []

# Typically, first message should be a systemMessage to give the AI a role
aiRole = SystemMessage("You are a helpful AI assistant")
chat_history.append(aiRole)

while True:
    query = input("User:")
    # To break out of this while loop
    if query.lower() == "exit":
        break
    # Add user message to chat history
    chat_history.append(HumanMessage(content=query))

    # Once we have the human message, we invoke the llm
    llm_result = llm.invoke(chat_history)
    response = llm_result.content
    # Add the response as AI message in the chat_history
    chat_history.append(AIMessage(content=response))

    print(f"AI: {response}")


print("Thankyou for chatting with us!")

