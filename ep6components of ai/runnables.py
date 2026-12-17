
# STEP 1: Import ChatOllama
from langchain_ollama import ChatOllama

# STEP 2: Import ChatPromptTemplate
from langchain_core.prompts import ChatPromptTemplate

# STEP 3: Import StrOutputParser
from langchain_core.output_parsers import StrOutputParser

# STEP 4: Create a prompt template
prompt_template = ChatPromptTemplate.from_messages([
    ("system", "you are an friendly {subject} teacher, explain simply in under one line with one real file example"),
    ("user", "{question}")
])

# STEP 5: Fill the prompt template with values
prompt = prompt_template.invoke({
    "subject": "social",
    "question": "what is war"
})

# STEP 6: Select the LLM model
model_name = "gemma3:270m"

# STEP 7: Initialize the Ollama model
llm = ChatOllama(model=model_name)

# STEP 8: Send the prompt to the LLM
response = llm.invoke(prompt)

# STEP 9: Create an output parser
parser = StrOutputParser()

# STEP 10: Convert the model response into plain text
response = parser.invoke(response)

# STEP 11: Print the final output
print(response)
