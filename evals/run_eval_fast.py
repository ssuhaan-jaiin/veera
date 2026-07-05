import json
import urllib.request
import time
import re

def parse_veera_output(text: str):
    sections = {}
    current_key = None
    
    lines = text.split('\n')
    for line in lines:
        line = line.strip()
        if not line:
            continue
            
        is_header = False
        possible_headers = [
            "VEERA SAFETY INTELLIGENCE BRIEF",
            "QUERY",
            "WHAT HAPPENED",
            "WHERE IT CLUSTERS",
            "WHY IT LIKELY HAPPENED",
            "WHAT SHOULD CHANGE",
            "INDIA / UK CONTEXT",
            "DATA SOURCES",
            "TRUST NOTE"
        ]
        
        # Check if line matches a header exactly, or is wrapped in bold (**HEADER**)
        clean_line = re.sub(r'\*\*', '', line).strip()
        
        for header in possible_headers:
            if clean_line.startswith(header):
                current_key = header
                sections[current_key] = ""
                is_header = True
                break
                
        if not is_header and current_key:
            sections[current_key] += line + "\n"
            
    return sections

def run():
    with open("evals/test_queries.json", "r") as f:
        queries = json.load(f)
        
    base_url = "http://127.0.0.1:8000"
    
    for i, q in enumerate(queries):
        if i not in [5, 6]:
            continue
        print(f"\nRunning eval {i+1}/{len(queries)}: {q['id']} - '{q['query']}'")
        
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
                    raw_text += part["text"]
                    
        sections = parse_veera_output(raw_text)
        
        expected = set(q["expected_output_sections"])
        found = set(sections.keys())
        
        missing = expected - found
        if missing:
            print(f"  [FAIL] Missing sections: {missing}")
            print(f"         Found: {found}")
            print(f"         RAW TEXT:\n{raw_text}")
        else:
            print(f"  [PASS] All expected sections found.")

if __name__ == "__main__":
    run()
