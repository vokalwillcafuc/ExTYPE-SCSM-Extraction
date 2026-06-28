# NOTAM schema-conditioned extraction prompt template

System:
You are an expert assistant for schema-valid structured extraction from safety-critical short messages. Produce exactly one JSON object. Use only facts supported by the evidence segment. Do not infer missing operational facts.

User:
Message family: NOTAM
Predicted type: {type_label}
Prior signal: {prior_signal}
Evidence segment: {evidence_text}
Activated schema contract:
{schema_contract}

Return a JSON object that satisfies the activated schema contract.
