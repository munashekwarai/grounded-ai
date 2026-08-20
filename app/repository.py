"""SQLite document/chunk index with replace-safe ingestion."""
import hashlib,json,sqlite3
from datetime import datetime
from pathlib import Path
from .models import Chunk,Document,Risk
class Repository:
 def __init__(self,path=':memory:'):
  if path!=':memory:':Path(path).parent.mkdir(parents=True,exist_ok=True)
  self.db=sqlite3.connect(path,check_same_thread=False);self.db.row_factory=sqlite3.Row
  self.db.executescript('''PRAGMA foreign_keys=ON;CREATE TABLE IF NOT EXISTS documents(document_id TEXT PRIMARY KEY,title TEXT NOT NULL,source_uri TEXT NOT NULL,content_sha256 TEXT NOT NULL,risk TEXT NOT NULL,ingested_at TEXT NOT NULL);CREATE TABLE IF NOT EXISTS chunks(chunk_id TEXT PRIMARY KEY,document_id TEXT NOT NULL REFERENCES documents(document_id) ON DELETE CASCADE,ordinal INTEGER NOT NULL,text TEXT NOT NULL,token_count INTEGER NOT NULL,risk TEXT NOT NULL,title TEXT NOT NULL,source_uri TEXT NOT NULL);CREATE INDEX IF NOT EXISTS chunks_document ON chunks(document_id,ordinal);''')
 def replace(self,document:Document,chunks:list[Chunk]):
  with self.db:
   self.db.execute('DELETE FROM documents WHERE document_id=?',(document.document_id,));self.db.execute('INSERT INTO documents VALUES(?,?,?,?,?,?)',(document.document_id,document.title,document.source_uri,document.content_sha256,document.risk.value,document.ingested_at.isoformat()))
   self.db.executemany('INSERT INTO chunks VALUES(?,?,?,?,?,?,?,?)',[(x.chunk_id,x.document_id,x.ordinal,x.text,x.token_count,x.risk.value,x.title,x.source_uri) for x in chunks])
 def chunks(self,include_quarantined=False):
  sql='SELECT * FROM chunks'+('' if include_quarantined else " WHERE risk!='QUARANTINED'")+' ORDER BY document_id,ordinal';return [Chunk(x['chunk_id'],x['document_id'],x['ordinal'],x['text'],x['token_count'],Risk(x['risk']),x['title'],x['source_uri']) for x in self.db.execute(sql)]
 def documents(self):return [dict(x) for x in self.db.execute('SELECT * FROM documents ORDER BY document_id')]
