import json,typer
from .core import ingest,answer
app=typer.Typer()
@app.command()
def ask(document:str,question:str):print(json.dumps(answer(question,ingest(document,open(document).read())),indent=2))
if __name__=="__main__":app()
