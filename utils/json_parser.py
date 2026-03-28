import json

def safe_json_loads(text: str):
    try:
        return json.loads(text)
    except Exception:
        print("\n[JSON ERROR] Raw LLM Output:\n", text)
        return {}