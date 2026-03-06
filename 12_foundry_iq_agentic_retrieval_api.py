"""在 Copilot SDK 中使用 Azure AI Search Knowledge Base Agentic Retrieval API"""

import asyncio
import sys
import os
import aiohttp
from copilot import CopilotClient, PermissionHandler
from copilot.tools import define_tool
from copilot.generated.session_events import SessionEventType
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Azure AI Search Foundry IQ 配置
SEARCH_ENDPOINT = os.getenv("AZURE_AI_SEARCH_ENDPOINT")
KNOWLEDGE_BASE_NAME = os.getenv("KNOWLEDGE_BASE_NAME")
KNOWLEDGE_SOURCE_NAME = os.getenv("KNOWLEDGE_SOURCE_NAME")
API_KEY = os.getenv("AZURE_AI_SEARCH_API_KEY")
API_VERSION = os.getenv("AZURE_AI_SEARCH_API_VERSION")


# Define a tool that Copilot can call
@define_tool(description="Search and retrieve knowledge about the Earth at night from Azure AI Search knowledge base. Use this tool to answer questions about urban lights, city structures, and Earth observation data.")
async def get_kb_result(question: str) -> str:
    """
    Query Azure AI Search Knowledge Base using Agentic Retrieval API.
    
    Args:
        question: The user's question about the Earth at night.
        
    Returns:
        The answer from the knowledge base.
    """
    url = f"{SEARCH_ENDPOINT}/knowledgebases/{KNOWLEDGE_BASE_NAME}/retrieve?api-version={API_VERSION}"
    
    headers = {
        "Content-Type": "application/json",
        "api-key": API_KEY
    }
    
    payload = {
        "messages": [{"role": "user", "content": [{"type": "text", "text": question}]}],
        "knowledgeSourceParams": [{
            "knowledgeSourceName": KNOWLEDGE_SOURCE_NAME,
            "kind": "searchIndex",
            "includeReferences": True,
            "includeReferenceSourceData": True,
            "alwaysQuerySource": True,
            "rerankerThreshold": 2.5
        }],
        "includeActivity": True,
        "retrievalReasoningEffort": {"kind": "low"}
    }
    
    async with aiohttp.ClientSession() as session:
        async with session.post(url, headers=headers, json=payload) as response:
            if response.status == 200:
                result = await response.json()
                return result.get("answer", "No answer found.")
            else:
                return f"Error: {response.status} - {await response.text()}"

async def main():
    client = CopilotClient()
    await client.start()

    session = await client.create_session({
        "model": "gpt-4.1",
        "streaming": True,
        "on_permission_request": PermissionHandler.approve_all,
        "tools": [get_kb_result],
    })

    def handle_event(event):
        if event.type == SessionEventType.ASSISTANT_MESSAGE_DELTA:
            sys.stdout.write(event.data.delta_content)
            sys.stdout.flush()
        if event.type == SessionEventType.SESSION_IDLE:
            print()

    session.on(handle_event)

    await session.send_and_wait({
        "prompt": "Why is the Phoenix nighttime street grid so sharply visible from space?"
    })

    await client.stop()

asyncio.run(main())
