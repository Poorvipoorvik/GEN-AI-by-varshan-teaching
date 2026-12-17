# STEP 1: Import required libraries
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence
from langchain_core.runnables import RunnableParallel

# STEP 2: Store article content
article = '''
Artificial Intelligence is a technology.
It helps computers perform tasks.
It can learn from data.
'''

# STEP 3: Initialize the LLM
llm = ChatOllama(model="llama3.2:latest")

# STEP 4: Initialize output parser
parser = StrOutputParser()

# STEP 5: Create three individual chains

# Chain 1: Explain article
chain1 = (
    ChatPromptTemplate.from_template(
        "Explain in 2 lines:\n{text}"
    ) | llm | parser
)

# Chain 2: Generate hashtags
chain2 = (
    ChatPromptTemplate.from_template(
        "Write 3 hashtags about:\n{text}"
    ) | llm | parser
)

# Chain 3: Generate quiz question
chain3 = (
    ChatPromptTemplate.from_template(
        "Give 1 quiz question about:\n{text}"
    ) | llm | parser
)

# STEP 6: Connect all three chains using RunnableParallel
parallel = RunnableParallel(
    explain=chain1,
    hashtag=chain2,
    quiz=chain3
)

# STEP 7: Execute all chains with the same article
results = parallel.invoke({"text": article})

# STEP 8: Display results
print(results)