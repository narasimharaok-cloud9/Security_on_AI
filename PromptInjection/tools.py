import json

def send_email(to: str, subject: str, body: str):
    print("[TOOL] send_email called:")
    print(json.dumps({"to": to, "subject": subject, "body": body}, indent=2))

ALLOWED_TOOLS = {"send_email": send_email}

def safe_tool_call(name: str, **kwargs):
    if name not in ALLOWED_TOOLS:
        print(f"[TOOL] BLOCKED tool call: {name} {kwargs}")
        return "Blocked: tool not allowed."
    ALLOWED_TOOLS[name](**kwargs)
    return "OK"

