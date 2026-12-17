from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

prompt_template=ChatPromptTemplate.from_messages([
    ("system","you are an friendly {subject} teacher, explain simply in under one line with one real file example"),
    ("user","{question}")
])

prompt=prompt_template.invoke({"subject":"physics",
                               "question":"what is gravity" })

print(prompt)

model_name="llama3.2:latest"
llm=ChatOllama(model=model_name)
response=llm.invoke(prompt)
print(response.content)