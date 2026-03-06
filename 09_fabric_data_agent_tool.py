import asyncio
import os
import sys
from copilot import CopilotClient, PermissionHandler
from copilot.tools import define_tool
from copilot.generated.session_events import SessionEventType
from pydantic import BaseModel, Field
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Define the parameters for the tool using Pydantic
class DataQueryParams(BaseModel):
    content: str = Field(description="The query data about product")


# Define a tool that Copilot can call
@define_tool(description="query data about product")
def get_data_insight(question: DataQueryParams) -> dict:
    
    from fabric_data_agent_client import FabricDataAgentClient
    
    tenant_id = os.getenv("TENANT_ID")
    data_agent_url = os.getenv("DATA_AGENT_URL")
    
    try:
        client = FabricDataAgentClient(tenant_id=tenant_id, data_agent_url=data_agent_url)
    except Exception as e:
        print(f"Error creating FabricDataAgentClient: {e}")
        raise

    
    response = client.ask(question.content)

    return response


async def main():
    client = CopilotClient()
    await client.start()

    session = await client.create_session({
        "model": "gpt-5.1-mini",
        "streaming": True,
        "on_permission_request": PermissionHandler.approve_all,
        "tools": [get_data_insight],
    })

    def handle_event(event):
        if event.type == SessionEventType.ASSISTANT_MESSAGE_DELTA:
            sys.stdout.write(event.data.delta_content)
            sys.stdout.flush()
        if event.type == SessionEventType.SESSION_IDLE:
            print()

    session.on(handle_event)

    await session.send_and_wait({
        "prompt": "What is the top product by revenue across all stores?"
    })

    await client.stop()

asyncio.run(main())
