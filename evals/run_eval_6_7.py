import json
import urllib.request
import time
import os
import sys
import pprint

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from evals.run_evals import run

if __name__ == "__main__":
    with open("evals/test_queries.json", "r") as f:
        queries = json.load(f)
    
    # Eval 6 and 7 are indices 5 and 6
    for idx in [5, 6]:
        q = queries[idx]
        print(f"\nRunning {q['id']} - '{q['query']}'")
        raw_text = run(q)
        print("RAW TEXT RETURNED:", repr(raw_text))

