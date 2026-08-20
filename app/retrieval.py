"""Small-corpus BM25 retrieval with auditable term evidence."""
import math
from collections import Counter
from .chunking import tokens
from .models import Evidence
from .repository import Repository
class Retriever:
 def __init__(self,repository:Repository,k1=1.5,b=.75):self.repository=repository;self.k1=k1;self.b=b
 def search(self,query:str,limit=5):
  query_terms=tuple(dict.fromkeys(tokens(query)));chunks=self.repository.chunks();n=len(chunks)
  if not query_terms or not n:return []
  counts=[Counter(tokens(x.text)) for x in chunks];avg=sum(x.token_count for x in chunks)/n;results=[]
  for item,tf in zip(chunks,counts):
   score=0.;matched=[]
   for term in query_terms:
    frequency=tf[term]
    if not frequency:continue
    containing=sum(1 for value in counts if value[term]);idf=math.log(1+(n-containing+.5)/(containing+.5));score+=idf*(frequency*(self.k1+1))/(frequency+self.k1*(1-self.b+self.b*item.token_count/avg));matched.append(term)
   if score:results.append(Evidence(item,round(score,6),tuple(matched)))
  return sorted(results,key=lambda x:(-x.score,x.chunk.chunk_id))[:max(1,min(limit,20))]
