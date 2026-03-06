"""在 Copilot SDK 中使用 Azure AI Search Knowledge Base - 使用 Agent Framework 封装为 Custom Tool"""

import asyncio
import sys
import os
from copilot import CopilotClient, PermissionHandler
from copilot.tools import define_tool
from copilot.generated.session_events import SessionEventType
from agent_framework import Agent
from agent_framework.azure import AzureAIAgentClient, AzureAISearchContextProvider
from azure.identity.aio import DefaultAzureCredential
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv(override=True)

# Azure AI Search Foundry IQ 配置
SEARCH_ENDPOINT = os.getenv("AZURE_AI_SEARCH_ENDPOINT")
KNOWLEDGE_BASE_NAME = os.getenv("KNOWLEDGE_BASE_NAME")
PROJECT_ENDPOINT = os.getenv("AZURE_AI_PROJECT_ENDPOINT")
MODEL_DEPLOYMENT_NAME = os.getenv("MODEL_DEPLOYMENT_NAME")


# Define a tool that Copilot can call - 使用 Agent Framework 内部实现
@define_tool(description="Search and retrieve knowledge about the Earth at night from Azure AI Search knowledge base. Use this tool to answer questions about urban lights, city structures, and Earth observation data.")
async def get_kb_result(question: str) -> str:
    """
    Query Azure AI Search Knowledge Base using Agent Framework with Agentic Retrieval.
    
    Args:
        question: The user's question about the Earth at night.
        
    Returns:
        The answer from the knowledge base.
    """
    missing = [
        name
        for name, value in {
            "AZURE_AI_SEARCH_ENDPOINT": SEARCH_ENDPOINT,
            "KNOWLEDGE_BASE_NAME": KNOWLEDGE_BASE_NAME,
            "AZURE_AI_PROJECT_ENDPOINT": PROJECT_ENDPOINT,
            "MODEL_DEPLOYMENT_NAME": MODEL_DEPLOYMENT_NAME,
        }.items()
        if not value
    ]
    if missing:
        return f"Configuration error: missing environment variables: {', '.join(missing)}"

    # Use managed identity for secure, keyless authentication
    credential = DefaultAzureCredential()
    try:
        async with (
            # Connect to Foundry IQ Knowledge Base for agentic retrieval
            AzureAISearchContextProvider(
                endpoint=SEARCH_ENDPOINT,
                knowledge_base_name=KNOWLEDGE_BASE_NAME,
                credential=credential,
                mode="agentic",
            ) as search,
            # Connect to Azure AI Foundry for model inference
            AzureAIAgentClient(
                project_endpoint=PROJECT_ENDPOINT,
                model_deployment_name=MODEL_DEPLOYMENT_NAME,
                credential=credential,
            ) as client,
            # Create an agent grounded in your Knowledge Base
            Agent(client=client, context_providers=[search]) as agent,
        ):
            # Query the knowledge base
            result = await agent.run(question)
            return result.text
    finally:
        await credential.close()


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
