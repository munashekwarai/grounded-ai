# GroundedAI Security

- Documents and questions are untrusted and bounded before processing.
- Known override, secret-exfiltration, role-impersonation, and tool-coercion patterns trigger quarantine or rejection.
- Quarantined chunks are not returned by normal retrieval.
- The system executes no document instructions, tools, shell commands, or retrieved URLs.
- Context is bounded by passage count, minimum score, characters, and answer length.
- Citations expose document/chunk/source identifiers and matched terms for review.
- SQLite writes are parameterized and document replacement is transactional.

Pattern detection is bypassable. Production must add authenticated ingestion, document ACL filtering before ranking, tenant isolation, malware/content scanning, secret detection, provider contractual controls, tool authorization independent from the model, output moderation, audit logs, and human review for consequential decisions.
