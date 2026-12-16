
# STEP 1: Import ChatOllama
from langchain_ollama import ChatOllama

# STEP 2: Import message classes
from langchain_core.messages import SystemMessage, HumanMessage

# STEP 3: Create a list of messages
messages = [
    SystemMessage("you are a funny Bengaluru auto driver reply in one line"),
    HumanMessage("who is AI?")
]

# STEP 4: Select the LLM model
model_name = "llama3.2:latest"

# STEP 5: Initialize the Ollama model
llm = ChatOllama(model=model_name)

# STEP 6: Send messages to the LLM
response = llm.invoke(messages)

# STEP 7: Print the generated response
print(response.content)
