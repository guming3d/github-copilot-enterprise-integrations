# GitHub Copilot SDK Samples

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/GitHub%20Copilot-SDK-8957e5?logo=github&logoColor=white" alt="GitHub Copilot SDK" />
  <img src="https://img.shields.io/badge/Azure%20AI-Foundry-0078D4?logo=microsoftazure&logoColor=white" alt="Azure AI Foundry" />
  <img src="https://img.shields.io/badge/License-MIT-green" alt="License" />
</p>

A collection of Python examples demonstrating how to use the **GitHub Copilot SDK** — from basic completions to advanced integrations with MCP servers, custom agents, Azure AI Foundry, and Microsoft Fabric.

一组 Python 示例，演示如何使用 **GitHub Copilot SDK** —— 从基础的文本补全到 MCP 服务器、自定义 Agent、Azure AI Foundry 和 Microsoft Fabric 的高级集成。

---

## Table of Contents / 目录

- [Prerequisites / 前置条件](#prerequisites--前置条件)
- [Installation / 安装](#installation--安装)
- [Sample Index / 示例索引](#sample-index--示例索引)
  - [01 – Basic Completion / 基础补全](#01--basic-completion--基础补全)
  - [02 – Streaming Response / 流式响应](#02--streaming-response--流式响应)
  - [03 – Multi-Model Selection / 多模型选择](#03--multi-model-selection--多模型选择)
  - [04 – Custom Agents / 自定义 Agent](#04--custom-agents--自定义-agent)
  - [05 – Custom Tools / 自定义工具](#05--custom-tools--自定义工具)
  - [06 – Interactive Tool Assistant / 交互式工具助手](#06--interactive-tool-assistant--交互式工具助手)
  - [07 – MCP Server (GitHub) / MCP 服务器（GitHub）](#07--mcp-server-github--mcp-服务器github)
  - [08 – MCP Server (Azure) / MCP 服务器（Azure）](#08--mcp-server-azure--mcp-服务器azure)
  - [09 – Fabric Data Agent Tool / Fabric 数据代理工具](#09--fabric-data-agent-tool--fabric-数据代理工具)
  - [10 – Foundry IQ Dedicated Agent / Foundry IQ 专用 Agent](#10--foundry-iq-dedicated-agent--foundry-iq-专用-agent)
  - [11 – Foundry IQ Agent Framework / Foundry IQ Agent 框架](#11--foundry-iq-agent-framework--foundry-iq-agent-框架)
  - [12 – Foundry IQ Agentic Retrieval API / Foundry IQ Agentic 检索 API](#12--foundry-iq-agentic-retrieval-api--foundry-iq-agentic-检索-api)
  - [13 – Foundry IQ MCP Server / Foundry IQ MCP 服务器](#13--foundry-iq-mcp-server--foundry-iq-mcp-服务器)
- [Environment Variables / 环境变量](#environment-variables--环境变量)
- [Project Structure / 项目结构](#project-structure--项目结构)
- [Contributing / 贡献](#contributing--贡献)
- [License / 许可证](#license--许可证)

---

## Prerequisites / 前置条件

| Requirement | Details |
|-------------|---------|
| **Python** | 3.10 or later / 3.10 及以上 |
| **GitHub Copilot** | An active Copilot subscription / 有效的 Copilot 订阅 |
| **Node.js** | Required for Azure MCP Server (sample 08) / Azure MCP 服务器示例 08 需要 |
| **Azure CLI** | Required for Azure/Foundry samples (08–13) / Azure/Foundry 示例 08–13 需要 |

---

## Installation / 安装

```bash
# Clone the repository / 克隆仓库
git clone https://github.com/<your-org>/github-copilot-sdk-samples.git
cd github-copilot-sdk-samples

# Create a virtual environment (recommended) / 创建虚拟环境（推荐）
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# Install dependencies / 安装依赖
pip install -r requirements.txt
```

Create a `.env` file at the project root for samples that need Azure or Fabric credentials (see [Environment Variables](#environment-variables--环境变量)).

在项目根目录创建 `.env` 文件，用于需要 Azure 或 Fabric 凭据的示例（参见[环境变量](#environment-variables--环境变量)）。

---

## Sample Index / 示例索引

### 01 – Basic Completion / 基础补全

> **File / 文件:** `01_basic_completion.py`

The simplest possible example — create a `CopilotClient`, start a session, send a prompt, and print the response.

最简单的示例 —— 创建 `CopilotClient`，启动会话，发送提示词并打印响应。

```bash
python 01_basic_completion.py
```

**Key concepts / 关键概念:** `CopilotClient`, `create_session`, `send_and_wait`, `PermissionHandler`

---

### 02 – Streaming Response / 流式响应

> **File / 文件:** `02_streaming_response.py`

Demonstrates real-time streaming of model output using event handlers. Tokens are printed as they arrive instead of waiting for the full response.

演示使用事件处理器实时流式输出模型结果。Token 到达时立即打印，而不是等待完整响应。

```bash
python 02_streaming_response.py
```

**Key concepts / 关键概念:** `streaming: True`, `SessionEventType.ASSISTANT_MESSAGE_DELTA`, `session.on()`

---

### 03 – Multi-Model Selection / 多模型选择

> **File / 文件:** `03_multi_model_selection.py`

Shows how to select different LLM models (e.g. `gpt-4.1`, `claude-opus-4.5`) when creating a session.

展示如何在创建会话时选择不同的 LLM 模型（如 `gpt-4.1`、`claude-opus-4.5`）。

```bash
python 03_multi_model_selection.py
```

**Key concepts / 关键概念:** `model` parameter, multi-model support / `model` 参数，多模型支持

---

### 04 – Custom Agents / 自定义 Agent

> **File / 文件:** `04_custom_agents.py`

Registers multiple custom agents (PR Reviewer, Python Expert, Debug Assistant) with specialized system prompts. Includes both scripted demos and a fully interactive mode where users invoke agents with `@agent-name` syntax.

注册多个自定义 Agent（PR 审查员、Python 专家、调试助手），每个 Agent 具有专用的系统提示词。包含脚本化演示和完全交互式模式，用户可以使用 `@agent-name` 语法调用 Agent。

```bash
python 04_custom_agents.py
```

**Key concepts / 关键概念:** `customAgents`, `@agent-name` routing, interactive REPL / 交互式 REPL

---

### 05 – Custom Tools / 自定义工具

> **File / 文件:** `05_custom_tools.py`

Defines a custom tool (`get_weather`) using the `@define_tool` decorator and Pydantic models. Copilot automatically calls the tool when the user asks about weather.

使用 `@define_tool` 装饰器和 Pydantic 模型定义自定义工具（`get_weather`）。当用户询问天气时，Copilot 会自动调用该工具。

```bash
python 05_custom_tools.py
```

**Key concepts / 关键概念:** `@define_tool`, Pydantic `BaseModel`, `tools` session parameter

---

### 06 – Interactive Tool Assistant / 交互式工具助手

> **File / 文件:** `06_interactive_tool_assistant.py`

Extends the custom tool example into a full interactive chat loop. Users can have a multi-turn conversation with a weather assistant that uses tool calling behind the scenes.

将自定义工具示例扩展为完整的交互式聊天循环。用户可以与天气助手进行多轮对话，助手在后台使用工具调用。

```bash
python 06_interactive_tool_assistant.py
```

**Key concepts / 关键概念:** Interactive chat loop, tool-augmented conversation / 交互式聊天循环，工具增强对话

---

### 07 – MCP Server (GitHub) / MCP 服务器（GitHub）

> **File / 文件:** `07_mcp_server_github.py`

Connects to the **GitHub MCP Server** over HTTP to give Copilot access to GitHub tools (user info, repos, issues, etc.).

通过 HTTP 连接 **GitHub MCP 服务器**，让 Copilot 获得访问 GitHub 工具的能力（用户信息、仓库、Issue 等）。

```bash
python 07_mcp_server_github.py
```

**Key concepts / 关键概念:** `mcp_servers` config, HTTP MCP transport / HTTP MCP 传输

---

### 08 – MCP Server (Azure) / MCP 服务器（Azure）

> **File / 文件:** `08_mcp_server_azure.py`

Connects to the **Azure MCP Server** via stdio transport to interact with Azure resources (list subscriptions, resource groups, etc.).

通过 stdio 传输连接 **Azure MCP 服务器**，与 Azure 资源交互（列出订阅、资源组等）。

```bash
python 08_mcp_server_azure.py
```

> **Note / 注意:** Requires Node.js and `npx` to be available. / 需要安装 Node.js 和 `npx`。

**Key concepts / 关键概念:** `mcp_servers` config, stdio MCP transport / stdio MCP 传输

---

### 09 – Fabric Data Agent Tool / Fabric 数据代理工具

> **File / 文件:** `09_fabric_data_agent_tool.py` + `fabric_data_agent_client.py`

Wraps a **Microsoft Fabric Data Agent** as a Copilot custom tool. Queries product data through the Fabric Data Agent API using interactive browser authentication.

将 **Microsoft Fabric 数据代理** 封装为 Copilot 自定义工具。通过 Fabric Data Agent API 使用浏览器交互式认证查询产品数据。

```bash
python 09_fabric_data_agent_tool.py
```

**Environment variables / 环境变量:** `TENANT_ID`, `DATA_AGENT_URL`

**Key concepts / 关键概念:** Fabric Data Agent SDK, custom tool wrapping external APIs / 封装外部 API 为自定义工具

---

### 10 – Foundry IQ Dedicated Agent / Foundry IQ 专用 Agent

> **File / 文件:** `10_foundry_iq_dedicated_agent.py`

Uses **Azure AI Foundry** to invoke a pre-configured dedicated agent that can access Azure AI Search knowledge bases and Bing Search. The agent is referenced by name and queried through the OpenAI Responses API.

使用 **Azure AI Foundry** 调用预配置的专用 Agent，该 Agent 可访问 Azure AI Search 知识库和 Bing 搜索。通过名称引用 Agent 并通过 OpenAI Responses API 进行查询。

```bash
python 10_foundry_iq_dedicated_agent.py
```

**Environment variables / 环境变量:** `AZURE_AI_PROJECT_ENDPOINT`, `AGENT_NAME`

**Key concepts / 关键概念:** `AIProjectClient`, agent reference, OpenAI Responses API

---

### 11 – Foundry IQ Agent Framework / Foundry IQ Agent 框架

> **File / 文件:** `11_foundry_iq_agent_framework.py`

Uses the **Agent Framework** with `AzureAISearchContextProvider` for agentic retrieval from a Foundry IQ knowledge base. Demonstrates the higher-level agent abstraction.

使用 **Agent Framework** 和 `AzureAISearchContextProvider` 从 Foundry IQ 知识库进行 Agentic 检索。演示更高层级的 Agent 抽象。

```bash
python 11_foundry_iq_agent_framework.py
```

**Environment variables / 环境变量:** `AZURE_AI_SEARCH_ENDPOINT`, `KNOWLEDGE_BASE_NAME`, `AZURE_AI_PROJECT_ENDPOINT`, `MODEL_DEPLOYMENT_NAME`

**Key concepts / 关键概念:** `Agent`, `AzureAISearchContextProvider`, agentic retrieval mode

---

### 12 – Foundry IQ Agentic Retrieval API / Foundry IQ Agentic 检索 API

> **File / 文件:** `12_foundry_iq_agentic_retrieval_api.py`

Calls the **Azure AI Search Agentic Retrieval REST API** directly via `aiohttp`. This is the lowest-level approach — useful when you need full control over the HTTP request.

通过 `aiohttp` 直接调用 **Azure AI Search Agentic Retrieval REST API**。这是最底层的方式 —— 适用于需要完全控制 HTTP 请求的场景。

```bash
python 12_foundry_iq_agentic_retrieval_api.py
```

**Environment variables / 环境变量:** `AZURE_AI_SEARCH_ENDPOINT`, `KNOWLEDGE_BASE_NAME`, `KNOWLEDGE_SOURCE_NAME`, `AZURE_AI_SEARCH_API_KEY`, `AZURE_AI_SEARCH_API_VERSION`

**Key concepts / 关键概念:** REST API, agentic retrieval, knowledge source parameters

---

### 13 – Foundry IQ MCP Server / Foundry IQ MCP 服务器

> **File / 文件:** `13_foundry_iq_mcp_server.py`

Connects to a **Foundry IQ Knowledge Base** as an MCP server over HTTP. The knowledge base exposes a `knowledge_base_retrieve` tool through the MCP protocol.

通过 HTTP 将 **Foundry IQ 知识库** 作为 MCP 服务器连接。知识库通过 MCP 协议暴露 `knowledge_base_retrieve` 工具。

```bash
python 13_foundry_iq_mcp_server.py
```

**Environment variables / 环境变量:** `AZURE_AI_SEARCH_ENDPOINT`, `KNOWLEDGE_BASE_NAME`, `AZURE_AI_SEARCH_API_KEY`

**Key concepts / 关键概念:** MCP over HTTP, Foundry IQ knowledge base as tool server

---

## Environment Variables / 环境变量

Create a `.env` file in the project root. Below are all variables used across the samples:

在项目根目录创建 `.env` 文件。以下是所有示例中使用的变量：

```dotenv
# Fabric Data Agent (Sample 09)
TENANT_ID=<your-azure-tenant-id>
DATA_AGENT_URL=<your-fabric-data-agent-url>

# Azure AI Foundry (Samples 10–13)
AZURE_AI_PROJECT_ENDPOINT=<your-foundry-project-endpoint>
AGENT_NAME=<your-foundry-agent-name>
MODEL_DEPLOYMENT_NAME=<your-model-deployment-name>

# Azure AI Search / Foundry IQ (Samples 11–13)
AZURE_AI_SEARCH_ENDPOINT=<your-search-endpoint>
KNOWLEDGE_BASE_NAME=<your-knowledge-base-name>
KNOWLEDGE_SOURCE_NAME=<your-knowledge-source-name>
AZURE_AI_SEARCH_API_KEY=<your-search-api-key>
AZURE_AI_SEARCH_API_VERSION=2025-11-01-Preview
```

> ⚠️ The `.env` file is git-ignored. Never commit secrets to source control.
>
> ⚠️ `.env` 文件已被 git 忽略。请勿将密钥提交到代码仓库。

---

## Project Structure / 项目结构

```
github-copilot-sdk-samples/
├── 01_basic_completion.py           # Basic prompt & response / 基础提示与响应
├── 02_streaming_response.py         # Streaming output / 流式输出
├── 03_multi_model_selection.py      # Multi-model support / 多模型支持
├── 04_custom_agents.py              # Custom agents with @mention / 自定义 Agent
├── 05_custom_tools.py               # Custom tool definition / 自定义工具定义
├── 06_interactive_tool_assistant.py # Interactive chat with tools / 交互式工具聊天
├── 07_mcp_server_github.py          # GitHub MCP Server / GitHub MCP 服务器
├── 08_mcp_server_azure.py           # Azure MCP Server / Azure MCP 服务器
├── 09_fabric_data_agent_tool.py     # Fabric Data Agent tool / Fabric 数据代理工具
├── 10_foundry_iq_dedicated_agent.py # Foundry IQ dedicated agent / Foundry IQ 专用 Agent
├── 11_foundry_iq_agent_framework.py # Foundry IQ Agent Framework / Agent 框架
├── 12_foundry_iq_agentic_retrieval_api.py  # Agentic Retrieval REST API / 检索 API
├── 13_foundry_iq_mcp_server.py      # Foundry IQ MCP Server / MCP 服务器
├── fabric_data_agent_client.py      # Fabric Data Agent client library / 客户端库
├── requirements.txt                 # Python dependencies / Python 依赖
├── .env                             # Environment variables (git-ignored) / 环境变量
└── .gitignore
```

---

## Contributing / 贡献

Contributions are welcome! Feel free to open issues or submit pull requests.

欢迎贡献！请随时提交 Issue 或 Pull Request。

1. Fork the repository / Fork 本仓库
2. Create a feature branch / 创建特性分支 (`git checkout -b feature/amazing-sample`)
3. Commit your changes / 提交更改 (`git commit -m 'Add amazing sample'`)
4. Push to the branch / 推送到分支 (`git push origin feature/amazing-sample`)
5. Open a Pull Request / 打开 Pull Request

---

## License / 许可证

This project is licensed under the [MIT License](LICENSE).

本项目使用 [MIT 许可证](LICENSE) 授权。
