
# STEP 1: Import ChatOllama
from langchain_ollama import ChatOllama

# STEP 2: Select the LLM model
model_name = "llama3.2:latest"

# STEP 3: Initialize the model with temperature
llm = ChatOllama(model=model_name, temperature=1.2)

# STEP 4: Send a prompt to the LLM
response = llm.invoke("what is ai")

# STEP 5: Print the generated response
print(response.content)
