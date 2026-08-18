# GroundedAI Architecture

## System context

GroundedAI separates ingestion from answering. Documents are size-checked, split into bounded chunks, and quarantined when they contain known instruction-like patterns. Safe chunks enter a lexical index. At query time, relevance scoring selects evidence and constructs a bounded context for a provider abstraction supporting local, mock, or optional external generation. Output controls cap responses and attach chunk-level sources. The evaluation runner reuses retrieval to measure expected-source recall.

## Component diagram

```mermaid
flowchart LR
  Files[Documents] --> Parse[Parser + size validation]
  Parse --> Guard[Injection-pattern quarantine]
  Guard --> Chunk[Bounded chunking]
  Chunk --> Index[(Lexical index)]
  Question[Validated question] --> Retrieve[Relevance scoring]
  Index --> Retrieve
  Retrieve --> Context[Bounded evidence context]
  Context --> Provider{Provider abstraction}
  Provider --> Local[LOCAL mode]
  Provider --> Mock[MOCK mode]
  Provider --> External[Optional external model]
  Local & Mock & External --> Output[Output controls]
  Output --> Citations[Answer + source citations]
  Dataset[Evaluation dataset] --> Runner[Evaluation runner]
  Runner --> Retrieve
```

## Data and control flow

The solid arrows show runtime data or control flow. Dotted arrows, where present, describe policy rather than runtime connectivity. Domain decisions remain independent of CLI and HTTP delivery so they can be tested without binding sockets or paid services. Inputs are validated before persistence or outbound I/O, and evidence is retained at the point where the system makes an operational decision.

## Trust boundaries

1. **External input boundary:** network targets, telemetry, identity requests, documents, logs, or field records are untrusted.
2. **Domain boundary:** validated values enter deterministic policy and state-transition logic.
3. **Persistence boundary:** parameterized or structured writes protect stored operational evidence.
4. **Operator boundary:** alerts, conflict choices, infrastructure deployment, and other consequential actions remain explicit operator responsibilities.

## Failure behavior

Adapters return explicit errors or states rather than manufacturing successful results. Timeouts and unavailable dependencies affect only the relevant operation. The limitations documented in the README define what cannot be inferred from the available evidence.
