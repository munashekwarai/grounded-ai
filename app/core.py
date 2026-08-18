import math,re
INJECTION=re.compile(r"ignore (all|previous)|system prompt|reveal (the )?secret",re.I)
def chunks(text,size=80):
 words=text.split();return [" ".join(words[i:i+size]) for i in range(0,len(words),size)]
def tokens(s):return set(re.findall(r"[a-z0-9]+",s.lower()))
def ingest(doc_id,text):
 if not doc_id or len(text)>1_000_000:raise ValueError("invalid document")
 return [{"id":f"{doc_id}#{i+1}","source":doc_id,"text":c,"quarantined":bool(INJECTION.search(c))} for i,c in enumerate(chunks(text))]
def retrieve(question,index,k=3):
 if INJECTION.search(question):raise ValueError("unsafe instruction pattern")
 q=tokens(question);scored=[]
 for c in index:
  if c["quarantined"]:continue
  score=len(q&tokens(c["text"]))/math.sqrt(max(1,len(q)*len(tokens(c["text"]))))
  if score:scored.append(({**c,"score":round(score,4)}))
 return sorted(scored,key=lambda x:(-x["score"],x["id"]))[:k]
def answer(question,index,provider=None):
 evidence=retrieve(question,index)
 if not evidence:return {"answer":"Insufficient grounded evidence.","citations":[],"mode":"LOCAL"}
 provider=provider or (lambda q,e:" ".join(x["text"] for x in e))
 return {"answer":provider(question,evidence)[:2000],"citations":[{"id":x["id"],"source":x["source"],"score":x["score"]} for x in evidence],"mode":"LOCAL"}
def evaluate(dataset,index):
 rows=[]
 for x in dataset:
  got={c["source"] for c in answer(x["question"],index)["citations"]};expected=set(x["expected_sources"]);rows.append({"question":x["question"],"source_recall":len(got&expected)/len(expected) if expected else 1})
 return {"cases":rows,"mean_source_recall":sum(x["source_recall"] for x in rows)/len(rows) if rows else 0}
