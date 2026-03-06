import asyncio
from copilot import CopilotClient, PermissionHandler

async def main():
    client = CopilotClient()
    await client.start()

    session = await client.create_session({
        "model": "claude-opus-4.5",
        "on_permission_request": PermissionHandler.approve_all,
    })
    response = await session.send_and_wait({"prompt": "hello world"})

    print(response.data.content)

    await client.stop()

asyncio.run(main())
