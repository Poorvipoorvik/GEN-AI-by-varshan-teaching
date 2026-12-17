
# STEP 1: Import ChatOllama
from langchain_ollama import ChatOllama

# STEP 2: Import ChatPromptTemplate
from langchain_core.prompts import ChatPromptTemplate

# STEP 3: Import StrOutputParser
from langchain_core.output_parsers import StrOutputParser

# STEP 4: Import RunnableSequence
from langchain_core.runnables import RunnableSequence

# STEP 5: Create a prompt template
prompt_template = ChatPromptTemplate.from_messages([
    ("system", "you are a friendly {subject} teacher, explain simply in under one line with one real-life example"),
    ("user", "{question}")
])

# STEP 6: Initialize the LLM model
llm = ChatOllama(model="gemma3:270m")

# STEP 7: Create an output parser
parser = StrOutputParser()

# STEP 8: Connect components using RunnableSequence
chain = RunnableSequence(prompt_template, llm, parser)

# STEP 9: Execute the chain using streaming
for chunk in chain.stream({
    "subject": "mentality",
    "question": "how does a loser feel"
}):
    print(chunk, end=" ", flush=True)
