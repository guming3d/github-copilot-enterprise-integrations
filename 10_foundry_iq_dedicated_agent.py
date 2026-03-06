"""在 Copilot SDK 中使用 Azure AI Search Knowledge Base - 使用 Agent Framework 封装为 Custom Tool"""

import asyncio
import sys
import os
from copilot import CopilotClient, PermissionHandler
from copilot.tools import define_tool
from copilot.generated.session_events import SessionEventType
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient
from pydantic import BaseModel, Field
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv(override=True)

# Azure AI Foundry 配置
PROJECT_ENDPOINT = os.getenv("AZURE_AI_PROJECT_ENDPOINT")
AGENT_NAME = os.getenv("AGENT_NAME")


# Define the parameters for the tool using Pydantic
class AgentQueryParams(BaseModel):
    content: str = Field(description="Search and retrieve knowledge about the Earth at night from Azure AI Search knowledge base. Use this tool to answer questions about urban lights, city structures, and Earth observation data. And something need use bing search.")

# Define a tool that Copilot can call - 使用 Agent Framework 内部实现
@define_tool(description="Search and retrieve knowledge about the Earth at night from Azure AI Search knowledge base. Use this tool to answer questions about urban lights, city structures, and Earth observation data. And something need use bing search.")
async def get_kb_bing_result(question: AgentQueryParams) -> str:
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
            "AZURE_AI_PROJECT_ENDPOINT": PROJECT_ENDPOINT,
            "AGENT_NAME": AGENT_NAME,
        }.items()
        if not value
    ]
    if missing:
        return f"Configuration error: missing environment variables: {', '.join(missing)}"

    with AIProjectClient(
        endpoint=PROJECT_ENDPOINT,
        credential=DefaultAzureCredential(),
    ) as project_client:
        # Get an existing agent
        agent = project_client.agents.get(agent_name=AGENT_NAME)
        print(f"Retrieved agent: {agent.name}")

        openai_client = project_client.get_openai_client()

        # Reference the agent to get a response
        response = openai_client.responses.create(
            input=[{"role": "user", "content": question.content}],
            extra_body={"agent": {"name": agent.name, "type": "agent_reference"}},
        )

        return response.output_text


async def main():
    client = CopilotClient()
    await client.start()

    session = await client.create_session({
        "model": "gpt-4.1",
        "streaming": True,
        "on_permission_request": PermissionHandler.approve_all,
        "tools": [get_kb_bing_result],
    })

    def handle_event(event):
        if event.type == SessionEventType.ASSISTANT_MESSAGE_DELTA:
            sys.stdout.write(event.data.delta_content)
            sys.stdout.flush()
        if event.type == SessionEventType.SESSION_IDLE:
            print()

    session.on(handle_event)

    await session.send_and_wait({
        "prompt": "tell me about the urban lights in New York City at night.",
    })

    await client.stop()

asyncio.run(main())
