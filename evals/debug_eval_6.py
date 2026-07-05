import json
import urllib.request
import time

def run():
    with open("evals/test_queries.json", "r") as f:
        queries = json.load(f)

    base_url = "http://127.0.0.1:8000"
    
    q = queries[5] # Eval 6
    print(f"\nDebugging: {q['id']} - '{q['query']}'")
    session_id = f"eval_session_{time.time()}"
    
    req = urllib.request.Request(f"{base_url}/apps/orchestrator/users/user/sessions/{session_id}", method="POST")
    urllib.request.urlopen(req)

    payload = json.dumps({
        "appName": "orchestrator",
        "userId": "user",
        "sessionId": session_id,
        "newMessage": {
            "role": "user",
            "parts": [{"text": q["query"]}]
        }
    }).encode('utf-8')
    
    req = urllib.request.Request(f"{base_url}/run", data=payload, headers={'Content-Type': 'application/json'}, method="POST")
    resp = urllib.request.urlopen(req)
    data = json.loads(resp.read().decode('utf-8'))
    
    raw_text = ""
    for event in data:
        content = event.get("content", {})
        parts = content.get("parts", [])
        for part in parts:
            if "text" in part:
                raw_text = part["text"]
                
    print("RAW OUTPUT:\n", raw_text)

if __name__ == "__main__":
    run()
