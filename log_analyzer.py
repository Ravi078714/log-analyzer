import os
import json
from openai import OpenAI


# -----------------------------
# Extract useful signals
# -----------------------------
def extract_context(log: dict):

    metadata = log.get("metadata", {})
    resource = metadata.get("resource", {})

    return {
        "service": log.get("service"),
        "level": log.get("level"),
        "event": log.get("event"),
        "component": metadata.get("component"),
        "operation": metadata.get("operation"),
        "error_code": metadata.get("error_code"),
        "duration_ms": metadata.get("duration_ms"),
        "dependency": metadata.get("dependency"),
        "cpu": resource.get("cpu"),
        "memory": resource.get("memory"),
    }


def build_prompt(context):

    return f"""

Analyze this system log context and provide:

1. Root Cause
2. Recommended Fix
3. Severity (LOW/MEDIUM/HIGH)

Log Context:
{json.dumps(context, indent=2)}

Keep response concise.
"""


def get_recommendation(prompt):

    response = client.chat.completions.create(
        model="gpt-5-mini",
        messages=[
            {"role": "system",
             "content": "You analyze system logs and suggest fixes."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )

    return response.choices[0].message.content


def analyze_log(log: dict):

    if log.get("level") != "ERROR":
        return "No action required."

    context = extract_context(log)
    prompt = build_prompt(context)

    recommendation = get_recommendation(prompt)

    return recommendation