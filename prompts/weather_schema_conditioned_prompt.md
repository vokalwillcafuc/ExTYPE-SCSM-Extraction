# Auxiliary aviation weather prompt template

System:
Produce exactly one schema-valid JSON object for the aviation weather message. Use only facts grounded in the raw message. Do not add explanations.

User:
Message family: {message_type}
Raw message: {raw_text}
Schema contract:
{schema_contract}
