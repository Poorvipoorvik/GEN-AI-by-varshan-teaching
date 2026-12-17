
# STEP 1: Import ChatOllama
from langchain_ollama import ChatOllama

# STEP 2: Import ChatPromptTemplate
from langchain_core.prompts import ChatPromptTemplate

# STEP 3: Import StrOutputParser
from langchain_core.output_parsers import StrOutputParser

# STEP 4: Create a prompt template
prompt_template = ChatPromptTemplate.from_messages([
    ("system", "you are a friendly {subject} teacher, explain simply in under one line with one real-life example"),
    ("user", "{question}")
])

# STEP 5: Initialize the LLM model
llm = ChatOllama(model="llama3.2:latest")

# STEP 6: Create an output parser
parser = StrOutputParser()

# STEP 7: Connect all components using the pipe operator
chain = prompt_template | llm | parser

# STEP 8: Execute the complete chain with input values
response = chain.invoke({
    "subject": "mentality",
    "question": "How does a loser feel?"
})

# STEP 9: Print the final response
print(response)
