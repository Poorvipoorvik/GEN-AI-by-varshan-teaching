
# STEP 1: Import ChatOllama
from langchain_ollama import ChatOllama

# STEP 2: Select the LLM model
model_name = "llama3.2:latest"

# STEP 3: Define different temperature values
temprature = [0, 0.5, 1.0]

# STEP 4: Run a loop for each temperature
for temp in temprature:

    # STEP 5: Initialize the model with current temperature
    llm = ChatOllama(model=model_name, temperature=temp)

    # STEP 6: Send a prompt to the LLM
    response = llm.invoke("what is love! ,reply in one line")

    # STEP 7: Print temperature and generated response
    print(f"temprature {temp}, output: {response.content}")
