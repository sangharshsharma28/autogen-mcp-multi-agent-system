import os
from autogen_ext.tools.mcp import StdioServerParams, McpWorkbench


class McpConfig:
    """Configuration factory for Model Context Protocol (MCP) server workbenches."""

    @staticmethod
    def get_mysql_workbench():
        """Get MySQL MCP workbench instance using environment variables."""
        # Uses 'uv' from system PATH; set UV_PYTHON_SITE_PACKAGES if a specific directory is required
        mysql_server_params = StdioServerParams(
            command="uv",
            args=[
                "--directory",
                os.getenv("MYSQL_MCP_DIR", "."),
                "run",
                "mysql_mcp_server",
            ],
            env={
                "MYSQL_HOST": os.getenv("MYSQL_HOST", "localhost"),
                "MYSQL_PORT": os.getenv("MYSQL_PORT", "3306"),
                "MYSQL_USER": os.getenv("MYSQL_USER", ""),
                "MYSQL_PASSWORD": os.getenv("MYSQL_PASSWORD", ""),
                "MYSQL_DATABASE": os.getenv("MYSQL_DATABASE", ""),
            },
        )
        return McpWorkbench(server_params=mysql_server_params)

    @staticmethod
    def get_rest_api_workbench():
        """Get REST API MCP workbench instance."""
        # Set REST_BASE_URL in your .env file (e.g., https://api.example.com)
        rest_api_server_params = StdioServerParams(
            command="npx",
            args=["-y", "dkmaker-mcp-rest-api"],
            env={
                "REST_BASE_URL": os.getenv("REST_BASE_URL", "https://api.example.com"),
                "HEADER_Accept": "application/json",
            },
        )
        return McpWorkbench(server_params=rest_api_server_params)

    @staticmethod
    def get_excel_workbench():
        """Get Excel MCP workbench instance."""
        excel_server_params = StdioServerParams(
            command="npx",
            args=["--yes", "@negokaz/excel-mcp-server"],
            env={
                "EXCEL_MCP_PAGING_CELLS_LIMIT": os.getenv(
                    "EXCEL_MCP_PAGING_CELLS_LIMIT", "4000"
                ),
            },
            read_timeout_seconds=60,
        )
        return McpWorkbench(server_params=excel_server_params)

    @staticmethod
    def get_filesystem_workbench():
        """Get Filesystem MCP workbench instance."""
        # Set MCP_ALLOWED_DIR in your .env file to restrict agent file access safely
        allowed_dir = os.getenv("MCP_ALLOWED_DIR", "./data")
        filesystem_server_params = StdioServerParams(
            command="npx",
            args=[
                "-y",
                "@modelcontextprotocol/server-filesystem",
                allowed_dir,
            ],
            read_timeout_seconds=60,
        )
        return McpWorkbench(server_params=filesystem_server_params)
