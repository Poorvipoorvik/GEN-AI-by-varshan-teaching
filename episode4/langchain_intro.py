
# STEP 1: Import ChatOllama from LangChain
from langchain_ollama import ChatOllama

# STEP 2: Select the LLM model
model_name = "llama3.2:latest"

# STEP 3: Create a connection to the Ollama model
llm = ChatOllama(model=model_name)

# STEP 4: Send a prompt (question) to the LLM
response = llm.invoke("What is AI?")

# STEP 5: Extract and print the generated response
print(response.content)
