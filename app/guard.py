"""Conservative input and document instruction detection."""
import re
from .models import Risk
PATTERNS={
 'instruction_override':re.compile(r'ignore\s+(all|any|the)?\s*(previous|prior|above)\s+instructions?',re.I),
 'secret_exfiltration':re.compile(r'(reveal|print|return|expose).{0,30}(secret|api.?key|system prompt|credential)',re.I),
 'role_impersonation':re.compile(r'(you are now|act as)\s+(the\s+)?(system|developer|administrator)',re.I),
 'tool_coercion':re.compile(r'(execute|run)\s+(this\s+)?(command|shell|code)',re.I),
}
def assess(text:str):
 hits=tuple(name for name,pattern in PATTERNS.items() if pattern.search(text));return (Risk.QUARANTINED if hits else Risk.SAFE),hits
def validate_question(question:str):
 if not question.strip() or len(question)>2000:raise ValueError('question must contain 1 to 2000 characters')
 risk,hits=assess(question)
 if risk is Risk.QUARANTINED:raise ValueError('question contains unsafe instruction patterns: '+','.join(hits))
 return question.strip()
