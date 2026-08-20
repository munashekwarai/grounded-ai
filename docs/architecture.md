# GroundedAI Architecture

GroundedAI separates four questions: may this content enter the index, which passages match, how much evidence may enter context, and can the answer be supported. Provider code never controls ingestion, retrieval, citations, or evaluation.

```mermaid
sequenceDiagram
 participant U as User
 participant S as Grounded service
 participant G as Input guard
 participant R as BM25 retriever
 participant P as Provider
 U->>S: question
 S->>G: validate length and instruction patterns
 G-->>S: accepted or rejected
 S->>R: ranked search
 R-->>S: chunks, scores, matched terms
 S->>S: minimum score + context budget
 alt no relevant evidence
  S-->>U: explicit refusal
 else evidence available
  S->>P: question + bounded evidence
  P-->>S: candidate answer
  S-->>U: bounded answer + source citations
 end
```

Documents and chunks persist separately. Re-ingesting a stable document ID transactionally replaces its prior chunks. Quarantined chunks remain visible in ingestion counts but are excluded from normal retrieval. BM25 combines term frequency, corpus rarity, and chunk-length normalization; stable chunk IDs break score ties deterministically.

An external provider can implement the provider protocol, but must receive only already-authorized bounded evidence and return text only. It must not gain index, filesystem, network-tool, or secret access through this interface.
