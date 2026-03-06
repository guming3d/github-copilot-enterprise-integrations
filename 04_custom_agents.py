import asyncio
import sys
from copilot import CopilotClient, PermissionHandler
from copilot.generated.session_events import SessionEventType

# 定义自定义 Agent 配置
CUSTOM_AGENTS = [
    {
        "name": "pr-reviewer",
        "displayName": "PR Reviewer",
        "description": "Reviews pull requests for best practices",
        "prompt": "You are an expert code reviewer. Focus on security, performance, and maintainability.",
    },
    {
        "name": "python-expert",
        "displayName": "Python Expert",
        "description": "Expert in Python programming and best practices",
        "prompt": "You are a Python expert. Help users write clean, efficient, and Pythonic code. Focus on PEP 8 standards, type hints, and modern Python features.",
    },
    {
        "name": "debugger",
        "displayName": "Debug Assistant",
        "description": "Helps debug code issues and find bugs",
        "prompt": "You are a debugging expert. Help users identify and fix bugs in their code. Provide step-by-step debugging strategies and explain root causes.",
    }
]


def print_separator():
    print("\n" + "=" * 60 + "\n")


def print_available_agents():
    """打印所有可用的 agents"""
    print("📋 Available Agents:")
    print("  [0] copilot (default) - GitHub Copilot default agent")
    for i, agent in enumerate(CUSTOM_AGENTS, 1):
        print(f"  [{i}] @{agent['name']} - {agent['description']}")
    print()


async def demo_with_default_agent(client: CopilotClient):
    """使用默认的 Copilot agent"""
    print_separator()
    print("🤖 Demo: Using DEFAULT Copilot Agent")
    print_separator()
    
    # 创建不带 custom agents 的 session (使用默认 copilot)
    session = await client.create_session({
        "model": "gpt-4.1",
        "streaming": True,
        "on_permission_request": PermissionHandler.approve_all,
    })

    def handle_event(event):
        if event.type == SessionEventType.ASSISTANT_MESSAGE_DELTA:
            sys.stdout.write(event.data.delta_content)
            sys.stdout.flush()
        if event.type == SessionEventType.SESSION_IDLE:
            print()

    session.on(handle_event)

    print("📝 Prompt: 'Explain what is Python list comprehension?'\n")
    print("💬 Response:")
    await session.send_and_wait({
        "prompt": "Explain what is Python list comprehension?"
    })


async def demo_with_custom_agent(client: CopilotClient, agent_name: str):
    """使用自定义 agent"""
    # 找到对应的 agent 配置
    agent_config = next((a for a in CUSTOM_AGENTS if a["name"] == agent_name), None)
    if not agent_config:
        print(f"❌ Agent '{agent_name}' not found!")
        return

    print_separator()
    print(f"🎯 Demo: Using Custom Agent - @{agent_config['name']}")
    print(f"   Display Name: {agent_config['displayName']}")
    print(f"   Description: {agent_config['description']}")
    print_separator()

    # 创建带 custom agents 的 session
    session = await client.create_session({
        "model": "gpt-4.1",
        "streaming": True,
        "on_permission_request": PermissionHandler.approve_all,
        "customAgents": CUSTOM_AGENTS,  # 注册所有自定义 agents
    })

    def handle_event(event):
        if event.type == SessionEventType.ASSISTANT_MESSAGE_DELTA:
            sys.stdout.write(event.data.delta_content)
            sys.stdout.flush()
        if event.type == SessionEventType.SESSION_IDLE:
            print()

    session.on(handle_event)

    # 根据不同的 agent 发送不同的测试 prompt
    prompts = {
        "pr-reviewer": "Review this code:\n```python\ndef calc(x,y): return x+y\n```",
        "python-expert": "How can I improve this code?\n```python\nresult = []\nfor i in range(10):\n    if i % 2 == 0:\n        result.append(i**2)\n```",
        "debugger": "Why does this code throw an error?\n```python\nmy_list = [1, 2, 3]\nprint(my_list[5])\n```"
    }

    prompt = prompts.get(agent_name, "Hello, can you help me?")
    
    # 使用 @agent_name 语法来调用特定的 custom agent
    full_prompt = f"@{agent_name} {prompt}"
    
    print(f"📝 Prompt: '{full_prompt}'\n")
    print(f"🎯 [{agent_config['displayName']}]: ", end="")
    await session.send_and_wait({
        "prompt": full_prompt
    })


def detect_agent_from_prompt(prompt: str) -> tuple[str, str]:
    """
    从 prompt 中检测使用的 agent
    返回 (agent_display_name, agent_emoji)
    """
    prompt_lower = prompt.strip().lower()
    
    # 检查是否使用了 @agent-name 语法
    if prompt_lower.startswith("@"):
        for agent in CUSTOM_AGENTS:
            if prompt_lower.startswith(f"@{agent['name'].lower()}"):
                return agent['displayName'], "🎯"
    
    # 默认使用 Copilot
    return "Copilot", "🤖"


async def interactive_mode(client: CopilotClient):
    """交互式模式 - 用户可以选择使用哪个 agent"""
    print_separator()
    print("🚀 Interactive Custom Agent Demo")
    print_separator()
    
    # 创建带 custom agents 的 session
    session = await client.create_session({
        "model": "gpt-4.1",
        "streaming": True,
        "on_permission_request": PermissionHandler.approve_all,
        "customAgents": CUSTOM_AGENTS,
    })

    # 用于存储当前使用的 agent 信息
    current_agent = {"name": "Copilot", "emoji": "🤖"}

    def handle_event(event):
        if event.type == SessionEventType.ASSISTANT_MESSAGE_DELTA:
            sys.stdout.write(event.data.delta_content)
            sys.stdout.flush()
        if event.type == SessionEventType.SESSION_IDLE:
            print()

    session.on(handle_event)

    print_available_agents()
    print("💡 Tips:")
    print("   - Type your message directly to use default Copilot")
    print("   - Use '@agent-name message' to use a custom agent")
    print("   - Type 'quit' or 'exit' to stop")
    print()

    while True:
        try:
            user_input = input("You: ").strip()
            if not user_input:
                continue
            if user_input.lower() in ["quit", "exit", "q"]:
                print("👋 Goodbye!")
                break

            # 检测使用的 agent
            agent_name, agent_emoji = detect_agent_from_prompt(user_input)
            current_agent["name"] = agent_name
            current_agent["emoji"] = agent_emoji

            # 显示响应的 agent 名字
            print(f"\n{agent_emoji} [{agent_name}]: ", end="")
            await session.send_and_wait({
                "prompt": user_input
            })
            print()

        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
            break


async def main():
    print("=" * 60)
    print("   GitHub Copilot Custom Agent Demo (Python SDK)")
    print("=" * 60)

    client = CopilotClient()
    await client.start()

    try:
        # 显示菜单
        print("\n📌 Select Demo Mode:")
        print("  [1] Demo with DEFAULT Copilot agent")
        print("  [2] Demo with PR Reviewer agent (@pr-reviewer)")
        print("  [3] Demo with Python Expert agent (@python-expert)")
        print("  [4] Demo with Debug Assistant agent (@debugger)")
        print("  [5] Interactive mode (try all agents)")
        print("  [6] Run all demos sequentially")
        print()

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            await demo_with_default_agent(client)
        elif choice == "2":
            await demo_with_custom_agent(client, "pr-reviewer")
        elif choice == "3":
            await demo_with_custom_agent(client, "python-expert")
        elif choice == "4":
            await demo_with_custom_agent(client, "debugger")
        elif choice == "5":
            await interactive_mode(client)
        elif choice == "6":
            # 运行所有 demos
            await demo_with_default_agent(client)
            for agent in CUSTOM_AGENTS:
                await demo_with_custom_agent(client, agent["name"])
        else:
            print("❌ Invalid choice. Running default demo...")
            await demo_with_default_agent(client)

    finally:
        await client.stop()


if __name__ == "__main__":
    asyncio.run(main())
