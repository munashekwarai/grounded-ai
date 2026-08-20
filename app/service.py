"""Secure ingestion, retrieval, context construction, and grounded answers."""
import hashlib
from datetime import datetime,timezone
from .chunking import chunk
from .guard import assess,validate_question
from .models import Answer,Document,Risk
from .providers import LocalExtractiveProvider,Provider
from .repository import Repository
from .retrieval import Retriever
class GroundedService:
 def __init__(self,repository:Repository,provider:Provider|None=None):self.repository=repository;self.provider=provider or LocalExtractiveProvider();self.retriever=Retriever(repository)
 def ingest(self,document_id,title,source_uri,text):
  if not document_id.strip() or len(document_id)>128:raise ValueError('document_id must contain 1 to 128 characters')
  if not title.strip() or len(title)>200:raise ValueError('title must contain 1 to 200 characters')
  if not source_uri.strip() or len(source_uri)>2048:raise ValueError('source_uri must contain 1 to 2048 characters')
  if not text.strip() or len(text)>1_000_000:raise ValueError('text must contain 1 to 1000000 characters')
  risk,_=assess(text);document=Document(document_id,title,source_uri,hashlib.sha256(text.encode()).hexdigest(),risk,datetime.now(timezone.utc));chunks=chunk(document,text);self.repository.replace(document,chunks);return {'document_id':document_id,'content_sha256':document.content_sha256,'risk':risk.value,'chunks':len(chunks),'quarantined_chunks':sum(x.risk is Risk.QUARANTINED for x in chunks)}
 def ask(self,question,limit=5,min_score=.05,max_context_chars=8000):
  question=validate_question(question);evidence=[x for x in self.retriever.search(question,limit) if x.score>=min_score];selected=[];used=0
  for item in evidence:
   if used+len(item.chunk.text)>max_context_chars:continue
   selected.append(item);used+=len(item.chunk.text)
  if not selected:return Answer('Insufficient grounded evidence.',(),self.provider.name,False,'NO_RELEVANT_EVIDENCE')
  text=self.provider.generate(question,selected).strip()[:4000]
  return Answer(text,tuple(x.citation() for x in selected),self.provider.name,True)
