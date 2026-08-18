from fastapi import FastAPI
from pydantic import BaseModel
from .core import ingest,answer
app=FastAPI(title="GroundedAI")
index=[]
class Doc(BaseModel):id:str;text:str
class Query(BaseModel):question:str
@app.post("/documents")
def add(x:Doc): index.extend(ingest(x.id,x.text));return {"chunks":len(index)}
@app.post("/query")
def query(x:Query):return answer(x.question,index)
