
# STEP 1: Import ChatOllama
from langchain_ollama import ChatOllama

# STEP 2: Import ChatPromptTemplate
from langchain_core.prompts import ChatPromptTemplate

# STEP 3: Create a prompt template
prompt_template = ChatPromptTemplate.from_messages([
    ("system", "you are an friendly {subject} teacher, explain simply in under one line with one real file example"),
    ("user", "{question}")
])

# STEP 4: Provide values for template variables
prompt = prompt_template.invoke({
    "subject": "physics",
    "question": "what is gravity"
})

# STEP 5: Display the generated prompt messages
print(prompt)

# STEP 6: Select the LLM model
model_name = "llama3.2:latest"

# STEP 7: Initialize the Ollama model
llm = ChatOllama(model=model_name)

# STEP 8: Send the formatted prompt to the LLM
response = llm.invoke(prompt)

# STEP 9: Print the AI-generated answer
print(response.content)
