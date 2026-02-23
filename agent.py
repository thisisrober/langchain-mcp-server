import asyncio
from dotenv import load_dotenv
import os
import getpass
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from src.ai_prompt import SYSTEM_MESSAGE
from src.functions.extract_tokens_and_mcp import extract_tokens_and_mcp

load_dotenv()

if not os.environ.get("OPENAI_API_KEY"):
    os.environ["OPENAI_API_KEY"] = getpass.getpass("Enter API key for OpenAI: ")

async def main():
    client = MultiServerMCPClient(
        {
            "math": {
                "transport": "stdio",
                "command": "python",
                "args": ["src/mcp-servers/math_server.py"],
            },
            "docs-langchain": {
                "transport": "http",
                "url": "https://docs.langchain.com/mcp",
            },
        }
    )

    tools = await client.get_tools()
    print(f"Tools disponibles: {[t.name for t in tools]}")
    agent = create_agent(
        "openai:gpt-4.1-mini",
        tools,
        system_prompt=SYSTEM_MESSAGE,
    )

    print("\nLangchain MCP Agent CLI. Type your question and press Enter. Type 'exit' to quit.\n")
    while True:
        user_input = input("User: ")
        if user_input.strip().lower() in ["exit", "quit"]:
            print("Exiting agent.")
            import sys
            sys.exit(0)
        try:
            response = await agent.ainvoke({"messages": [{"role": "user", "content": user_input}]})
            last_msg = response["messages"][-1]
            print("=" * 20 + "AI Response" + "=" * 20)
            print(getattr(last_msg, "content", last_msg.__dict__.get("content", "")))
            print("=" * 51)
            tokens, mcp = extract_tokens_and_mcp(response)
            print(f"Total tokens used: {tokens if tokens is not None else 'unknown'}")
            print(f"Tool used: {mcp if mcp is not None else 'none'}")
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    asyncio.run(main())