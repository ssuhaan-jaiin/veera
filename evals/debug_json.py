import json
import urllib.request
import time

def run():
    base_url = "http://127.0.0.1:8000"
    query = "Show me accident hotspots in Greater Manchester"
    
    session_id = f"eval_session_{time.time()}"
    req = urllib.request.Request(f"{base_url}/apps/orchestrator/users/user/sessions/{session_id}", method="POST")
    urllib.request.urlopen(req)

    payload = json.dumps({
        "appName": "orchestrator",
        "userId": "user",
        "sessionId": session_id,
        "newMessage": {
            "role": "user",
            "parts": [{"text": query}]
        }
    }).encode('utf-8')
    
    req = urllib.request.Request(f"{base_url}/run", data=payload, headers={'Content-Type': 'application/json'}, method="POST")
    resp = urllib.request.urlopen(req)
    data = json.loads(resp.read().decode('utf-8'))
    
    print(json.dumps(data, indent=2))

if __name__ == "__main__":
    run()
