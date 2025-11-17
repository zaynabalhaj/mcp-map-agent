import asyncio
import os

from dotenv import load_dotenv
from agents import Agent, Runner, set_default_openai_api
from agents.mcp import MCPServerStdio

# Load OPENAI_API_KEY from .env
load_dotenv(override=True)
set_default_openai_api(os.getenv("OPENAI_API_KEY"))


async def main() -> None:
    """
    Start two MCP servers (geocoding + routing) via stdio
    and expose them to a single Map Agent.
    """
    geocoding_params = {
        "command": "python",
        "args": ["servers/geocoding_server/server.py"],
    }

    routing_params = {
        "command": "python",
        "args": ["servers/routing_server/server.py"],
    }

    # Create MCP server connections
    async with MCPServerStdio(
        name="geocoding_server",
        params=geocoding_params,
    ) as geocoding_mcp, MCPServerStdio(
        name="routing_server",
        params=routing_params,
    ) as routing_mcp:

        # Single assistant agent that can use both mcp servers
        map_agent = Agent(
            name="Map Assistant",
            instructions=(
                "You are a helpful mapping assistant. "
                "Use the geocoding_server tools for address / coordinate lookup, "
                "and routing_server tools for routes, travel time, and distance matrices. "
                "Explain results clearly to the user."
            ),
           
            mcp_servers=[geocoding_mcp, routing_mcp],
            model="gpt-4o-mini" 
        )

        print(" Map Agent is ready. Type 'exit' to quit.\n")

        runner = Runner()

        while True:
            user_input = input("User: ")
            if user_input.strip().lower() in {"exit", "quit"}:
                break

            result = await runner.run(map_agent, user_input)
            print("\nAssistant:\n", result.output_text, "\n")


if __name__ == "__main__":
    asyncio.run(main())
