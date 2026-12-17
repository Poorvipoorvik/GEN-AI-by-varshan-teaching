from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence
from langchain_core.runnables import RunnableParallel

article = '''
Artificial Intelligence is a technology.
It helps computers perform tasks.
It can learn from data.
'''
llm=ChatOllama(model="llama3.2:latest")
parser=StrOutputParser()
chain1=ChatPromptTemplate.from_template("explain in 2 lines:\n {text}")|llm |parser
chain2=ChatPromptTemplate.from_template("write 3  hashtag about:\n {text}")|llm |parser
chain3=ChatPromptTemplate.from_template("give 1 quize question about :\n {text}")|llm |parser
Parallel=RunnableParallel(explain=chain1,hashtag=chain2,quize=chain3)
results=Parallel.invoke({"text":article})
print(results)