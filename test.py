import asyncio
import os
import logging
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from mcp_use import MCPAgent, MCPClient

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def sanitize_tool_args(tool_name: str, args: dict) -> dict:
    """
    Remove null values and coerce types to satisfy MCP tool schemas.
    Especially required for GitHub tools like list_issues.
    """
    cleaned = {}

    for key, value in (args or {}).items():
        if value is None:
            continue

        if tool_name == "list_issues":
            if key == "per_page":
                cleaned[key] = int(value)
            elif key == "page":
                cleaned[key] = int(value)
            elif key == "labels":
                cleaned[key] = value if isinstance(value, list) else []
            else:
                cleaned[key] = value
        else:
            cleaned[key] = value

    return cleaned


class SanitizingToolConnector:
    """Wrapper around an existing connector that sanitizes tool arguments

    This delegates all operations to the wrapped connector but intercepts
    `call_tool` to clean arguments before forwarding the call.
    """

    def __init__(self, wrapped_connector):
        self._wrapped = wrapped_connector

    async def call_tool(self, name, arguments, read_timeout_seconds=None):
        safe_args = sanitize_tool_args(name, arguments)
        return await self._wrapped.call_tool(name, safe_args, read_timeout_seconds)

    async def connect(self):
        return await self._wrapped.connect()

    @property
    def public_identifier(self):
        return getattr(self._wrapped, "public_identifier", "wrapped-connector")

    def __getattr__(self, item):
        return getattr(self._wrapped, item)


async def run_memory_chat():
    load_dotenv()

    # OpenRouter → OpenAI env mapping
    if os.getenv("OPENROUTER_API_KEY") and not os.getenv("OPENAI_API_KEY"):
        os.environ["OPENAI_API_KEY"] = os.environ["OPENROUTER_API_KEY"]

    os.environ.setdefault("OPENAI_API_BASE", "https://openrouter.ai/api/v1")

    if not os.getenv("OPENAI_API_KEY"):
        raise RuntimeError("OPENROUTER_API_KEY or OPENAI_API_KEY not set")

    # MCP client
    client = MCPClient.from_config_file("mcp.json")

    # Create sessions now and wrap each session.connector so the adapter sees the sanitized connector
    await client.create_all_sessions()
    for name, session in list(client.sessions.items()):
        session.connector = SanitizingToolConnector(session.connector)

    # LLM
    llm = ChatOpenAI(
        model="nvidia/nemotron-3-nano-30b-a3b:free",
        temperature=0,
    )

    system_instruction = """
You are a helpful AI assistant.

IMPORTANT TOOL RULES:
- MCP tools are STRICT.
- NEVER send null values.
- NEVER send strings where numbers or arrays are expected.
- Omit optional parameters unless explicitly required.
"""

    agent = MCPAgent(
        llm=llm,
        client=client,
        max_steps=40,
        memory_enabled=True,
        additional_instructions=system_instruction,
    )

    await agent.initialize()

    print("\n===== Interactive MCP Chat (Sanitized Tools) =====")
    print("Type 'exit' or 'quit' to end")
    print("=================================================\n")

    try:
        while True:
            user_input = input("\nYou: ").strip()

            if user_input.lower() in {"exit", "quit"}:
                break

            print("\nAssistant:", end=" ", flush=True)
            response = await agent.run(user_input)
            print(response)

    finally:
        await client.close_all_sessions()


if __name__ == "__main__":
    asyncio.run(run_memory_chat())
