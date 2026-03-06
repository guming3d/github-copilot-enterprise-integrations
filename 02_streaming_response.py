import asyncio
import sys
from copilot import CopilotClient, PermissionHandler
from copilot.generated.session_events import SessionEventType

async def main():
    client = CopilotClient()
    await client.start()

    session = await client.create_session({
        "model": "gpt-5",
        "streaming": True,
        "on_permission_request": PermissionHandler.approve_all,
    })

    # Listen for response chunks
    def handle_event(event):
        if event.type == SessionEventType.ASSISTANT_MESSAGE_DELTA:
            print("====== New Delta Received begin ======")
            sys.stdout.write(event.data.delta_content)
            sys.stdout.flush()
            print("====== New Delta Received end ======")
        if event.type == SessionEventType.SESSION_IDLE:
            print()  # New line when done

    session.on(handle_event)

    await session.send_and_wait({"prompt": "Tell me a short joke. And then tell me what the life's meaning is."})

    await client.stop()

asyncio.run(main())
