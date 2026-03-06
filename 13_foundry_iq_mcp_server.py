"""在 Copilot SDK 中使用 Azure AI Search Knowledge Base MCP Server"""

import asyncio
import os
import sys
from copilot import CopilotClient, PermissionHandler
from copilot.generated.session_events import SessionEventType
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv(override=True)

# Azure AI Search Foundry IQ 配置
ENDPOINT = os.getenv("AZURE_AI_SEARCH_ENDPOINT")
BASE_NAME = os.getenv("KNOWLEDGE_BASE_NAME")
API_KEY = os.getenv("AZURE_AI_SEARCH_API_KEY")

# 构建 MCP endpoint（参考 GitHub MCP 的 HTTP 格式）
# Azure AI Search MCP endpoint 对外表现为 streamable HTTP（POST）
# 工具已通过测试确认存在：knowledge_base_retrieve
# 知识库描述："the book of earth at night"
MCP_ENDPOINT = f"{ENDPOINT}/knowledgebases/{BASE_NAME}/mcp?api-version=2025-11-01-Preview"


async def main():
    missing = [
        name
        for name, value in {
            "AZURE_AI_SEARCH_ENDPOINT": ENDPOINT,
            "KNOWLEDGE_BASE_NAME": BASE_NAME,
            "AZURE_AI_SEARCH_API_KEY": API_KEY,
        }.items()
        if not value
    ]
    if missing:
        raise ValueError(f"Missing required environment variables: {', '.join(missing)}")

    print(f"MCP Endpoint: {MCP_ENDPOINT}")
    print("-" * 80)
    
    client = CopilotClient()
    await client.start()

    # 简化的系统消息
    instructions = """
You are a helpful assistant. Use the available tools when needed to answer questions.
"""

    # 尝试添加正确的 Accept header 来满足 Azure MCP 的要求
    session = await client.create_session({
        "streaming": True,
        "on_permission_request": PermissionHandler.approve_all,
        "system_message": instructions,
        "mcp_servers": {
            "azure-kb": {
                "type": "http",
                "tools": ["*"],
                "timeout": 120000,
                "url": MCP_ENDPOINT,
                "headers": {
                    "api-key": API_KEY,
                    "Accept": "application/json, text/event-stream"
                }
            }
        }
    })
    
    print("Session created successfully\n")

    def handle_event(event):
        if event.type == SessionEventType.ASSISTANT_MESSAGE_DELTA:
            sys.stdout.write(event.data.delta_content)
            sys.stdout.flush()
        elif event.type == SessionEventType.TOOL_EXECUTION_PARTIAL_RESULT:
            progress = getattr(event.data, "progress_message", None)
            if progress:
                print(f"\n[MCP progress] {progress}")
        elif event.type == SessionEventType.SESSION_ERROR:
            print(f"\n[Session error] {event.data}")
        elif event.type == SessionEventType.SESSION_IDLE:
            print()

    session.on(handle_event)

    await session.send_and_wait({
        "prompt": "Use the azure-kb MCP tool to answer: Why is the Phoenix nighttime street grid so sharply visible from space?"
    }, timeout=120)

    await client.stop()


if __name__ == "__main__":
    asyncio.run(main())
