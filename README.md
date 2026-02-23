<div align="center">

# langchain-mcp-agent

Conversational AI agent for the terminal — LangChain + MCP Servers + token tracking.

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python)](https://www.python.org/)
[![LangChain](https://img.shields.io/badge/LangChain-MCP-1C3C3C?style=for-the-badge)](https://python.langchain.com/)
[![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4.1--mini-412991?style=for-the-badge&logo=openai)](https://platform.openai.com/)
[![License](https://img.shields.io/badge/License-MIT-22c55e?style=for-the-badge)](LICENSE)

</div>

---

## 📖 Overview

A conversational agent running in the terminal, built with LangChain and connected to MCP (Model Context Protocol) servers. The agent delegates specific operations to MCP servers instead of resolving them internally, and reports the tokens consumed and tools invoked after each response.

| MCP Server | Purpose | Tools |
|---|---|---|
| **math** | Mathematical operations via stdio | `add`, `multiply` |
| **docs-langchain** | Query the official LangChain documentation | `SearchDocsByLangChain` |

## 🛠️ Technologies

| Layer | Stack |
|---|---|
| **Agent** | LangChain · LangGraph · `create_agent` |
| **LLM** | OpenAI GPT-4.1-mini |
| **MCP** | `langchain-mcp-adapters` · `MultiServerMCPClient` · stdio transport |
| **Config** | `python-dotenv` |

## 📂 Project Structure

```
├── agent.py                        Entry point — agent CLI
├── .env                            Environment variables (OPENAI_API_KEY)
├── pyproject.toml                  Project metadata & dependencies (uv)
└── src/
    ├── ai_prompt.py                Agent system prompt
    ├── mcp-servers/
    │   └── math_server.py          MCP server for math operations
    └── functions/
        └── extract_tokens_and_mcp.py   Token and tool usage extraction
```

## 🚀 Installation & Usage

**1. Clone the repo and install dependencies:**

```bash
git clone https://github.com/yourusername/langchain-mcp-agent.git
cd langchain-mcp-agent
uv sync
```

> If you don't have `uv` installed: `pip install uv` or check the [uv docs](https://docs.astral.sh/uv/).

**2. Set your API key in `.env`:**

```env
OPENAI_API_KEY=sk-...
```

**3. Run the agent:**

```bash
python agent.py
```

**Example session:**

```
Tools available: ['add', 'multiply']
Langchain MCP Agent CLI. Type your question and press Enter. Type 'exit' to quit.

User: how much is 99 + 123
AI Response: The sum of 99 + 123 is 222.
Total tokens used: 127
MCP used: add

User: how much is 23 * 12352
AI Response: 23 multiplied by 12352 is 284096.
Total tokens used: 129
MCP used: multiply

User: exit
Exiting agent.
```

## ⚙️ How it works

The agent follows the ReAct (Reason + Act) pattern. For each user message:

1. The LLM receives the message along with the system prompt and the schemas of all available tools
2. It decides whether to invoke an MCP tool or respond directly
3. If a tool is invoked, the MCP server executes the operation and returns the result
4. The LLM generates the final response using the real result
5. Total tokens consumed and tools invoked are extracted and displayed

> **Note on tokens:** using MCP does not reduce token consumption — on the contrary, it adds extra context (tool schemas, tool calls, and tool results). The value of MCP lies in reliability and the ability to run real operations outside the LLM.

## 🧩 Adding new MCP servers

In `agent.py`, extend the `MultiServerMCPClient` dictionary:

```python
client = MultiServerMCPClient(
    {
        "math": {
            "transport": "stdio",
            "command": "python",
            "args": ["src/mcp-servers/math_server.py"],
        },
        "my_server": {
            "transport": "stdio",
            "command": "python",
            "args": ["src/mcp-servers/my_server.py"],
        },
    }
)
```

Each server must implement the MCP protocol and expose its tools with a name, description, and parameter schema.

## 📝 License

MIT — feel free to use and adapt.

---

<div align="center">
  Made with ❤️ by <a href="https://thisisrober.es">thisisrober</a>
</div>