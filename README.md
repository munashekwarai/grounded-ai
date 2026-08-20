# GroundedAI

**Artificial Intelligence · Data · Backend · AI Security**

> **EXPERIMENTAL** — GroundedAI is a transparent local reference for retrieval, citations, refusal, prompt-injection handling, and evaluation. Citations do not guarantee truth.

## Problem

A direct question-to-LLM call can hallucinate, ignore organizational documentation, produce unsupported claims, or obey malicious instructions embedded in retrieved files. Users cannot see what evidence was used or whether retrieval worked.

## Who This Helps

Engineering, knowledge-management, security, and data teams evaluating document-grounded assistants without committing to a paid model API or opaque vector platform.

## Why It Matters

An answer that sounds confident but lacks evidence can produce incorrect operational decisions. Hidden prompt injection can redirect generation. Without source tracking and repeatable evaluation, teams cannot distinguish retrieval failure from generation failure.

## Constraints

The complete ingest, retrieve, answer, citation, and evaluation path must run offline. Inputs and context must be bounded. Unsafe instruction-like content must not enter retrieval. The system must refuse unsupported questions and remain explicit about experimental limitations.

## Solution

Documents receive stable IDs, SHA-256 content hashes, source URIs, risk assessment, and overlapping chunks. Quarantined chunks are excluded from a persisted SQLite index. A small-corpus BM25 retriever returns scored passages and matched terms. Context construction enforces passage and character budgets. Local extractive and deterministic mock providers share one provider interface. Answers include chunk-level citations or an explicit insufficient-evidence refusal. Evaluation measures expected-source recall and refusal accuracy.

## Architecture

```mermaid
flowchart LR
 Documents --> Validate[Size and metadata validation]
 Validate --> Guard[Instruction-risk assessment]
 Guard --> Chunk[Overlapping deterministic chunks]
 Chunk --> Index[(SQLite chunk index)]
 Question --> QGuard[Question injection validation]
 QGuard --> Retrieve[BM25 retrieval]
 Index --> Retrieve
 Retrieve --> Budget[Context score and size budget]
 Budget --> Provider{Provider abstraction}
 Provider --> Local[LOCAL extractive]
 Provider --> Mock[MOCK deterministic]
 Provider --> Optional[Optional external adapter]
 Local & Mock & Optional --> Output[Bounded answer or refusal]
 Output --> Citations[Chunk, document, URI, score, terms]
 Dataset[Evaluation dataset] --> Evaluate[Source recall + refusal accuracy]
 Evaluate --> Retrieve
```

## Implemented Features

- Document IDs, titles, source URIs, SHA-256 hashes, risk, and ingestion time.
- One-megabyte document limit and replace-safe transactional ingestion.
- Deterministic overlapping chunking with stable chunk IDs and token counts.
- Conservative document and question injection-pattern detection.
- Quarantine that excludes unsafe chunks from retrieval.
- Persisted SQLite document/chunk index with foreign keys.
- BM25 term-frequency, inverse-document-frequency, and length normalization.
- Ranked evidence with scores and exact matched query terms.
- Passage-count, minimum-score, context-size, and output-size controls.
- `LOCAL` extractive and `MOCK` provider modes with no paid API.
- Explicit unsupported-question refusal.
- Chunk/document/title/source URI citations.
- Evaluation runner for expected-source recall and refusal accuracy.
- REST ingestion, inventory, question, health, and evaluation endpoints.
- CLI ingestion, asking, and dataset evaluation.

## Technology Stack

Python supplies deterministic parsing, hashing, tokenization, and SQLite persistence. FastAPI and Typer expose API and CLI workflows. A dependency-light BM25 implementation keeps ranking inspectable. The provider protocol allows an external model adapter without coupling retrieval or evaluation to one vendor.

## Setup and Usage

```bash
python -m venv .venv && . .venv/bin/activate
pip install -e '.[dev]'
grounded-ai ingest backup-policy docs/backup-policy.md --title 'Backup Policy'
grounded-ai ask 'How long are backups retained?'
grounded-ai evaluate-dataset evaluation.example.json
```

```bash
GROUNDEDAI_DB=./data/grounded.db uvicorn app.api:app --host 127.0.0.1 --port 8004
curl -X POST http://127.0.0.1:8004/documents -H 'content-type: application/json' \
 -d '{"document_id":"policy","title":"Policy","source_uri":"policy.md","text":"Backups are retained for thirty days."}'
curl -X POST http://127.0.0.1:8004/query -H 'content-type: application/json' -d '{"question":"How long are backups retained?"}'
```

## Testing

```bash
pytest -q
python -m compileall -q app tests
```

Tests prove hashing, chunking, source tracking, ranking, citations, refusal, document quarantine, question rejection, mock mode, evaluation metrics, and REST workflows without network or paid APIs.

## Security

Documents and questions are untrusted. Pattern detection is one defense, not a complete prompt-injection solution. Keep authorization filters ahead of retrieval, separate tenant indexes, never place secrets in model context, constrain tools independently from model text, redact logs, and review external provider data handling. The reference does not execute tools or document instructions.

## Limitations

- **EXPERIMENTAL**, small-corpus lexical retrieval; no embeddings, OCR, PDF parser, semantic reranker, or production-scale index.
- Pattern matching cannot detect every prompt injection or determine whether prose is true.
- Local extractive mode joins evidence; it does not synthesize like an LLM.
- Citations prove which passages were supplied, not factual correctness or logical entailment.
- Evaluation source recall and refusal accuracy are limited metrics, not an AI accuracy claim.
- No tenant identity, document ACL, external provider implementation, or human review workflow.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md). New retrieval or defense behavior needs adversarial, refusal, citation, and evaluation tests. Evaluation fixtures must be marked **SIMULATED**.
