"""Generation provider abstraction with offline implementations."""
from typing import Protocol
from .models import Evidence
class Provider(Protocol):
 name:str
 def generate(self,question:str,evidence:list[Evidence])->str:...
class LocalExtractiveProvider:
 name='LOCAL'
 def generate(self,question,evidence):
  sentences=[]
  for item in evidence:
   candidate=item.chunk.text.strip()
   if candidate:sentences.append(candidate)
  return ' '.join(sentences)[:3000] if sentences else 'Insufficient grounded evidence.'
class MockProvider:
 name='MOCK'
 def generate(self,question,evidence):return f'MOCK RESPONSE supported by {len(evidence)} retrieved passages.'
