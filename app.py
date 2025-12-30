from fastapi import FastAPI
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langserve import add_routes
import uvicorn
import os
from dotenv import load_dotenv

load_dotenv()
os.environ["GOOGLE_API_KEY"]=os.getenv("GOOGLE_API_KEY")
## Langmith tracking
os.environ["LANGCHAIN_TRACING_V2"]="true"
os.environ["LANGCHAIN_API_KEY"]=os.getenv("LANGCHAIN_API_KEY")

app=FastAPI(
    title="Langchain Server",
    version="1.0",
    description=" A simple Chatbot API "
)

add_routes( app, ChatGoogleGenerativeAI(model="gemini-2.5-flash"),path="/googleai")

model=ChatGoogleGenerativeAI(model="gemini-2.5-flash")
prompt=ChatPromptTemplate.from_template("Write an essay about {topic} in 5 lines and very simple language for class 2nd in bulleting format")

add_routes(app,prompt|model,path="/essay")

if __name__=="__main__":
    uvicorn.run(app,host="localhost",port=8000)

