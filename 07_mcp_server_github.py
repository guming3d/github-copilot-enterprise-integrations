"""在 Copilot SDK 中使用 Azure MCP Server"""

import asyncio
import sys
from copilot import CopilotClient, PermissionHandler
from copilot.generated.session_events import SessionEventType


async def main():
    client = CopilotClient()
    await client.start()

    # 使用 stdio 模式启动 Azure MCP server
    session = await client.create_session({
        "streaming": True,
        "on_permission_request": PermissionHandler.approve_all,
        "mcp_servers": {
            "github": {
                "type": "http",
                "url": "https://api.githubcopilot.com/mcp/"
            }
        }
    })

    def handle_event(event):
        if event.type == SessionEventType.ASSISTANT_MESSAGE_DELTA:
            sys.stdout.write(event.data.delta_content)
            sys.stdout.flush()
        elif event.type == SessionEventType.SESSION_IDLE:
            print()

    session.on(handle_event)

    await session.send_and_wait({
        ## "prompt": "github mcp server中提供了哪些工具？"
        "prompt": "当前github的用户信息是什么？"
    })

    await client.stop()


if __name__ == "__main__":
    asyncio.run(main())
