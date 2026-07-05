import asyncio
import json

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


def parse_mcp_content(content):
    parsed_items = []

    for item in content:
        text = item.text

        try:
            parsed = json.loads(text)

            if isinstance(parsed, str):
                parsed = json.loads(parsed)

            parsed_items.append(parsed)

        except Exception:
            parsed_items.append(text)

    if len(parsed_items) == 1:
        return parsed_items[0]

    return parsed_items


async def _call_mcp_tool(tool_name: str, arguments: dict):

    server_params = StdioServerParameters(
        command="python",
        args=["resume_scanner_ai/mcp_server.py"]
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:

            await session.initialize()

            result = await session.call_tool(
                tool_name,
                arguments
            )

            return parse_mcp_content(result.content)


def call_mcp_tool(tool_name: str, arguments: dict):
    return asyncio.run(
        _call_mcp_tool(tool_name, arguments)
    )


def rank_resumes_via_mcp(resume_folder: str, jd_path: str):
    try:
        result = call_mcp_tool(
            "rank_all_resumes",
            {
                "resume_folder": resume_folder,
                "jd_path": jd_path
            }
        )
        if isinstance(result, dict):
            return [result]
        if result:
            return result
        raise RuntimeError("empty result from MCP server")
    except Exception as e:
        # Fallback for environments that can't spawn the MCP stdio subprocess
        # (e.g. some hosted/cloud sandboxes). Same ranking logic, called directly.
        print(f"[mcp_client] MCP path unavailable ({e}); using direct fallback.")
        from ranker import rank_resumes
        return rank_resumes(resume_folder, jd_path)


def match_cv_with_jd_via_mcp(resume_path: str, jd_path: str):
    return call_mcp_tool(
        "match_cv_with_jd",
        {
            "resume_path": resume_path,
            "jd_path": jd_path
        }
    )