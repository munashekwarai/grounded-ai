import os
from fastapi import FastAPI,HTTPException,Query
from pydantic import BaseModel,Field
from .evaluation import evaluate
from .providers import LocalExtractiveProvider,MockProvider
from .repository import Repository
from .service import GroundedService
class Doc(BaseModel):document_id:str=Field(min_length=1,max_length=128);title:str=Field(min_length=1,max_length=200);source_uri:str=Field(min_length=1,max_length=2048);text:str=Field(min_length=1,max_length=1_000_000)
class Query(BaseModel):question:str=Field(min_length=1,max_length=2000);limit:int=Field(default=5,ge=1,le=20);min_score:float=Field(default=.05,ge=0)
class Dataset(BaseModel):cases:list[dict]=Field(max_length=1000)
repository=Repository(os.getenv('GROUNDEDAI_DB',':memory:'));service=GroundedService(repository,MockProvider() if os.getenv('GROUNDEDAI_MODE')=='MOCK' else LocalExtractiveProvider());app=FastAPI(title='GroundedAI',version='0.2.0')
@app.get('/health')
def health():return {'status':'ok','documents':len(repository.documents()),'mode':service.provider.name}
@app.post('/documents',status_code=201)
def ingest(value:Doc):
 try:return service.ingest(**value.model_dump())
 except ValueError as exc:raise HTTPException(422,str(exc)) from None
@app.get('/documents')
def documents():return repository.documents()
@app.post('/query')
def query(value:Query):
 try:return service.ask(**value.model_dump()).to_dict()
 except ValueError as exc:raise HTTPException(422,str(exc)) from None
@app.post('/evaluations')
def run_evaluation(value:Dataset):return evaluate(service,value.cases)
