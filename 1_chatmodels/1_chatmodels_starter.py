from langchain_openai import ChatOpenAI;
from dotenv import load_dotenv;

# Load env file
load_dotenv();

# Chat model to be used in this file, this will only be from OpenAI since we have imported only OpenAIs chat model from langChain
llm = ChatOpenAI(model="gpt-4o") 

# INVOKE is the function to use all the LLMs
result = llm.invoke("What is langhchain?") 

print(result.content)