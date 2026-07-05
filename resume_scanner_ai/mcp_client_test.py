import asyncio
import os

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():

    print("\n===== CLIENT INFO =====")
    print("Current Working Directory:")
    print(os.getcwd())

    server_params = StdioServerParameters(
        command="python",
        args=["resume_scanner_ai/mcp_server.py"]
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:

            await session.initialize()

            print("\n===== AVAILABLE MCP TOOLS =====")

            tools = await session.list_tools()

            for tool in tools.tools:
                print("-", tool.name)

            print("\n===== TEST 1: READ RESUME =====")

            read_result = await session.call_tool(
                "read_resume_file",
                {
                    "file_path": "data/resumes/sample_resume.pdf"
                }
            )

            print(read_result.content)

            print("\n===== TEST 2: MATCH CV WITH JD =====")

            match_result = await session.call_tool(
                "match_cv_with_jd",
                {
                    "resume_path": "data/resumes/sample_resume.pdf",
                    "jd_path": "data/jds/sample_jd.txt"
                }
            )

            print(match_result.content)


if __name__ == "__main__":
    asyncio.run(main())