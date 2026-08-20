import json,typer
from pathlib import Path
from .evaluation import evaluate
from .providers import MockProvider
from .repository import Repository
from .service import GroundedService
app=typer.Typer(no_args_is_help=True)
def svc(database,mode='LOCAL'):return GroundedService(Repository(database),MockProvider() if mode=='MOCK' else None)
@app.command()
def ingest(document_id:str,path:str,title:str|None=None,source_uri:str|None=None,database:str='./data/grounded.db'):
 print(json.dumps(svc(database).ingest(document_id,title or Path(path).name,source_uri or path,Path(path).read_text(encoding='utf8')),indent=2))
@app.command()
def ask(question:str,database:str='./data/grounded.db',mode:str='LOCAL'):print(json.dumps(svc(database,mode).ask(question).to_dict(),indent=2))
@app.command()
def evaluate_dataset(path:str,database:str='./data/grounded.db'):print(json.dumps(evaluate(svc(database),json.loads(Path(path).read_text())['cases']),indent=2))
if __name__=='__main__':app()
