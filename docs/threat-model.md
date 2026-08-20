# GroundedAI Threat Model

| Threat | Implemented control | Residual requirement |
|---|---|---|
| Prompt injection in documents | Risk patterns and retrieval quarantine | Layered classifiers, provenance, review, tool isolation |
| Malicious question override | Length bound and instruction-pattern rejection | Abuse monitoring and stronger policy models |
| Cross-tenant retrieval | Single-tenant local repository only | Mandatory ACL/tenant filter before scoring |
| Secret disclosure | No tools/secrets in context by design | Secret scanning, redaction, managed provider policy |
| Unsupported answer | Minimum evidence and explicit refusal | Entailment checks and human review |
| Citation laundering | Scores, terms, stable chunk/source identifiers | Verify source authority and claim-to-passage support |
| Resource exhaustion | Document, query, result, context, output, dataset bounds | Authentication, quotas, rate limits, scalable index |
| Index poisoning | Hashes, source tracking, replace-safe IDs, quarantine | Trusted publisher identity and approval workflow |
| External-provider data leakage | No external provider included | Contract, region, retention, encryption, egress controls |

Citations and retrieval scores do not prove truth. Pattern defenses do not solve prompt injection. Evaluation metrics apply only to the supplied **SIMULATED** dataset and are not an accuracy, safety, or production-readiness certification.
