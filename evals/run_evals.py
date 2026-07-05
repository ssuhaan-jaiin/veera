import json
import urllib.request
import urllib.error
import time

def parse_veera_output(raw_text):
    sections = [
        "QUERY", "WHAT HAPPENED", "WHERE IT CLUSTERS", "WHY IT LIKELY HAPPENED",
        "WHAT SHOULD CHANGE", "INDIA / UK CONTEXT", "DATA SOURCES", "TRUST NOTE"
    ]
    found = []
    for s in sections:
        if f"{s}\n" in raw_text or f"\n{s}" in raw_text or raw_text.startswith(s):
            found.append(s)
    return found

def run():
    with open("evals/test_queries.json", "r") as f:
        queries = json.load(f)

    base_url = "http://127.0.0.1:8000"
    
    for idx, q in enumerate(queries):
        print(f"\nRunning eval {idx+1}/10: {q['id']} - '{q['query']}'")
        session_id = f"eval_session_{time.time()}"
        
        try:
            req = urllib.request.Request(f"{base_url}/apps/orchestrator/users/user/sessions/{session_id}", method="POST")
            urllib.request.urlopen(req)
        except Exception as e:
            print(f"  Failed to create session: {e}")
            continue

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
        try:
            resp = urllib.request.urlopen(req)
            data = json.loads(resp.read().decode('utf-8'))
            
            raw_text = ""
            if isinstance(data, list):
                for event in data:
                    content = event.get("content", {})
                    parts = content.get("parts", [])
                    for part in parts:
                        if "text" in part:
                            raw_text += part["text"]
            
            found_sections = parse_veera_output(raw_text)
            missing = set(q["expected_output_sections"]) - set(found_sections)
            
            if missing:
                print(f"  [FAIL] Missing sections: {missing}")
                print(f"         Found: {found_sections}\n         RAW TEXT:\n{raw_text}")
            else:
                print(f"  [PASS] All expected sections found.")
                
        except Exception as e:
            print(f"  [ERROR] {e}")

if __name__ == "__main__":
    run()
