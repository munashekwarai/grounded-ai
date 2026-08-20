"""Evaluation runner for expected-source retrieval and refusal behavior."""
from .service import GroundedService
def evaluate(service:GroundedService,dataset:list[dict]):
 cases=[]
 for item in dataset:
  answer=service.ask(item['question']);retrieved={x['document_id'] for x in answer.citations};expected=set(item.get('expected_document_ids',[]));should_refuse=bool(item.get('should_refuse',False))
  recall=len(retrieved&expected)/len(expected) if expected else 1.;refusal_correct=(not answer.grounded)==should_refuse
  cases.append({'id':item['id'],'source_recall':round(recall,4),'refusal_correct':refusal_correct,'retrieved_document_ids':sorted(retrieved)})
 return {'cases':cases,'mean_source_recall':round(sum(x['source_recall'] for x in cases)/len(cases),4) if cases else 0,'refusal_accuracy':round(sum(x['refusal_correct'] for x in cases)/len(cases),4) if cases else 0}
