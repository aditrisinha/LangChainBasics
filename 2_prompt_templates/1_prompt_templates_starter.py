from langchain_core.messages import SystemMessage, HumanMessage, AIMessage;
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI;

# Load env file
load_dotenv();

# Chat model to be used in this file, this will only be from OpenAI since we have imported only OpenAIs chat model from langChain
llm = ChatOpenAI(model="gpt-4o") 

# This is a prompt with templates, but langChain cannot understand this
template = "Write a {tone} email to {company} expressing interest in the {position} position, mentioning {skill} as a key strength. Keep it to 4 lines max"

# So we use this function to create a template
prompt_template = ChatPromptTemplate.from_template(template)

# And then give values to the variables
prompt = prompt_template.invoke({
    "tone": "energetic",
    "company": "apple",
    "position": "software engineer",
    "skill": "react"
})

# The problem with this approach is that prompt_template.invoke will always create a HumanMessage prompt
# Ideally we want the first message to be a System Message so we create a tuple to solve this problem

messages = [
    ("system", "You are a comedian who tells jokes about {topic}."),
    ("human", "Tell me {joke_count} jokes."),
]

# Instead of using from_template, we use from_messages function
prompt_template = ChatPromptTemplate.from_messages(messages)
prompt = prompt_template.invoke({"topic": "lawyers", "joke_count": 3})
result = llm.invoke(prompt)
print(result)
