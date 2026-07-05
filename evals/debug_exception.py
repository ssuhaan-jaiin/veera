import sys
import os
import asyncio
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from google.adk.app.runner import AgentRunner
from agents.orchestrator.agent import root_agent

async def test():
    try:
        runner = AgentRunner(root_agent)
        result = await runner.run("Show me accident hotspots in Greater Manchester")
        print("RESULT:")
        print(result.text)
    except Exception as e:
        print("EXCEPTION CAUGHT:", repr(e))

if __name__ == "__main__":
    asyncio.run(test())
