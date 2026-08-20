"""Deterministic paragraph-aware chunking with overlap."""
import hashlib,re
from .guard import assess
from .models import Chunk,Document
TOKEN=re.compile(r"[A-Za-z0-9][A-Za-z0-9_'’-]*")
def tokens(text):return TOKEN.findall(text.lower())
def chunk(document:Document,text:str,size=120,overlap=20):
 if not 20<=size<=500 or not 0<=overlap<size:raise ValueError('invalid chunk size or overlap')
 words=text.split();values=[];start=0;ordinal=0
 while start<len(words):
  section=' '.join(words[start:start+size]);risk,_=assess(section);chunk_id=f'{document.document_id}#{ordinal+1}'
  values.append(Chunk(chunk_id,document.document_id,ordinal,section,len(tokens(section)),risk,document.title,document.source_uri));ordinal+=1
  if start+size>=len(words):break
  start+=size-overlap
 return values
