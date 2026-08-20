"""Grounded retrieval domain contracts."""
from __future__ import annotations
from dataclasses import asdict,dataclass,field
from datetime import datetime,timezone
from enum import StrEnum
class Risk(StrEnum): SAFE='SAFE';REVIEW='REVIEW';QUARANTINED='QUARANTINED'
@dataclass(frozen=True,slots=True)
class Document:
 document_id:str;title:str;source_uri:str;content_sha256:str;risk:Risk;ingested_at:datetime=field(default_factory=lambda:datetime.now(timezone.utc))
@dataclass(frozen=True,slots=True)
class Chunk:
 chunk_id:str;document_id:str;ordinal:int;text:str;token_count:int;risk:Risk;title:str;source_uri:str
@dataclass(frozen=True,slots=True)
class Evidence:
 chunk:Chunk;score:float;matched_terms:tuple[str,...]
 def citation(self):return {'chunk_id':self.chunk.chunk_id,'document_id':self.chunk.document_id,'title':self.chunk.title,'source_uri':self.chunk.source_uri,'score':self.score,'matched_terms':list(self.matched_terms)}
@dataclass(frozen=True,slots=True)
class Answer:
 text:str;citations:tuple[dict,...];mode:str;grounded:bool;refusal_reason:str|None=None
 def to_dict(self):
  value=asdict(self);value["citations"]=list(value["citations"]);return value
