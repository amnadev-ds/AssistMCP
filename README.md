# AssistMCP

A custom MCP (Model Context Protocol) server built in Python, integrated end-to-end with Claude Desktop. Built as part of a Professional Practices final project.

## Features

Exposes two custom tools to Claude:

- **greet** — returns a greeting
- **add_numbers** — adds two numbers together

## Setup

1. Clone this repository
2. Make sure Python is installed
3. Add the server to your Claude Desktop config (`claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "assistmcp": {
      "command": "python",
      "args": ["path/to/mcp_server.py"]
    }
  }
}
```

4. Restart Claude Desktop — the tools will now be available in your conversations.

## Tech Stack

- Python
- Model Context Protocol (MCP)

## Author

Amna Khurram

## License

MIT
