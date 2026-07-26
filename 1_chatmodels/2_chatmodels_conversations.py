from langchain_core.messages import SystemMessage, HumanMessage, AIMessage;
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI;

# Load env file
load_dotenv();

# Chat model to be used in this file, this will only be from OpenAI since we have imported only OpenAIs chat model from langChain
llm = ChatOpenAI(model="gpt-4o") 

# Messages will contain systemMessage(AI's roles), humanMessage(user input) and AIMessage(AI response)
messages = [
    SystemMessage("You are a social media marketing expert"),
    HumanMessage("Give me a short tip to create an engaging instagram post")
]

# These messages will now become the input to the LLM
result = llm.invoke(messages)

#Print the result
print(result.content)

#After getting the result, we can again pass the response as AIMessage in the messages array and then put another HumanMessage
# Example:
# messages = [
#     SystemMessage("You are a social media marketing expert"),
#     HumanMessage("Give me a short tip to create an engaging instagram post"),
#     AIMessage("To create an engaging Instagram post, focus on storytelling through visuals and captions. Use high-quality images or videos that evoke emotion or curiosity and pair them with a relatable, authentic caption. Encourage interaction by asking a question, using call-to-action phrases, or incorporating popular and relevant hashtags to increase visibility. Consistency in posting and maintaining a cohesive aesthetic also helps in building a connection with your audience."),
#     HumanMessage("<YOUR_NEXT_QUESTIONS")
# ]

# This can be made dynamic (supposed to be dynamic)