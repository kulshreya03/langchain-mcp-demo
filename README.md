# LangChain MCP Demo

## Overview

This project demonstrates the integration of the **Model Context Protocol (MCP)** with **LangChain** to build AI agents that can interact with both local and remote MCP servers. MCP allows AI models to access external tools and data sources in a standardized way, enabling seamless communication between AI assistants and various services.

The demo includes examples of connecting to local MCP servers (running via stdio or HTTP) and remote MCP servers (like GitHub Copilot and XWeather APIs), showcasing how to leverage MCP for enhanced AI capabilities.

## What is MCP (Model Context Protocol)?

The Model Context Protocol (MCP) is an open protocol that enables AI models to securely access external tools, data sources, and services. It standardizes how AI assistants can interact with the world beyond their training data, allowing for:

- **Tool Integration**: Access to calculators, APIs, databases, etc.
- **Data Sources**: Real-time information from web services, local files, etc.
- **Secure Communication**: Standardized transport mechanisms (stdio, HTTP, WebSocket)
- **Extensibility**: Easy addition of new tools and servers

### Local vs Remote MCP

- **Local MCP**: Servers run on the same machine, communicating via stdio (standard input/output) or local HTTP. Ideal for custom tools, local data processing, and development.
- **Remote MCP**: Servers hosted externally, accessed via HTTP/WebSocket. Suitable for cloud services, APIs, and shared resources.

## Features

- **Multi-Server Support**: Connect to multiple MCP servers simultaneously (local and remote)
- **LangChain Integration**: Use LangChain agents to orchestrate tool usage
- **Local Servers**:
  - Math Server: Provides addition and multiplication tools
  - Weather Server: Mock weather data retrieval
- **Remote Servers**:
  - GitHub MCP: Access GitHub repositories and data
  - XWeather MCP: Real weather data from XWeather API
- **Multiple LLMs**: Support for Google Gemini and Groq models
- **Async Operations**: Full asynchronous support for efficient processing

## Tech Stack

- **Python 3.8+**
- **LangChain**: Framework for building AI applications
- **FastMCP**: Lightweight MCP server implementation
- **LangChain MCP Adapters**: Bridge between LangChain and MCP
- **Google Generative AI (Gemini)**: LLM provider
- **Groq**: Alternative LLM provider
- **python-dotenv**: Environment variable management
- **MCP Protocol**: Core protocol implementation

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd langchain-mcp-demo
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:
   Create a `.env` file in the root directory with the following variables:
   ```env
   # For GitHub MCP
   GITHUB_TOKEN=your_github_token

   # For XWeather MCP
   XWEATHER_CLIENT_ID=your_xweather_client_id
   XWEATHER_CLIENT_SECRET=your_xweather_client_secret

   # For Google Gemini
   GOOGLE_API_KEY=your_google_api_key

   # For Groq (optional)
   GROQ_API_KEY=your_groq_api_key
   ```

## Usage

### Running Local Servers

1. **Start the Weather Server** (HTTP transport):
   ```bash
   python weather_server.py
   ```
   This starts a server on `http://127.0.0.1:8000/mcp`

2. **Run the Client** (connects to local math and remote weather):
   ```bash
   python client.py
   ```

### Remote Server Examples

1. **GitHub MCP Demo**:
   ```bash
   python main.py
   ```
   This connects to GitHub's MCP server and lists your repositories.

2. **XWeather MCP Demo**:
   ```bash
   python x_weather_demo.py
   ```
   This queries current weather data using the XWeather API.

## Workflow

1. **Define MCP Servers**: Create server configurations specifying transport type (stdio/http) and connection details
2. **Initialize Client**: Use `MultiServerMCPClient` to manage multiple server connections
3. **Load Tools**: Extract available tools from MCP servers using `load_mcp_tools()`
4. **Create Agent**: Build a LangChain agent with the LLM and loaded tools
5. **Execute Queries**: Send user messages to the agent, which uses appropriate tools to respond

## Steps Involved

### Creating an MCP Server

1. Import FastMCP: `from fastmcp import FastMCP`
2. Create server instance: `mcp = FastMCP("ServerName")`
3. Define tools using decorators: `@mcp.tool()`
4. Run the server: `mcp.run(transport="stdio" or "streamable-http")`

### Connecting to MCP Servers

1. Configure server details in a dictionary
2. Initialize `MultiServerMCPClient` with configurations
3. Use context manager to establish sessions
4. Load tools from sessions
5. Create and use LangChain agents

### Local vs Remote Differences

- **Local (stdio)**: Direct subprocess communication, no network required
- **Local (HTTP)**: Server runs on localhost, client connects via HTTP
- **Remote**: Client connects to external URLs with authentication

## Learning Outcomes

This project demonstrates:

- **MCP Fundamentals**: Understanding server-client architecture and tool exposure
- **Transport Mechanisms**: stdio for local, HTTP for network communication
- **LangChain Integration**: How to incorporate external tools into AI workflows
- **Multi-Modal AI**: Combining different data sources and APIs
- **Async Programming**: Handling concurrent operations in Python
- **API Authentication**: Managing tokens and credentials securely

## Project Structure

```
langchain-mcp-demo/
├── client.py              # Multi-server client example
├── main.py                # GitHub MCP demo
├── math_server.py        # Local math tools server
├── weather_server.py     # Local weather mock server
├── x_weather_demo.py      # XWeather API demo
├── requirements.txt       # Python dependencies
├── example.txt            # Sample output from XWeather demo
└── README.md              # This file
```

## Contributing

Feel free to extend this demo by:

- Adding more MCP servers
- Implementing additional tools
- Supporting more LLM providers
- Creating more complex agent workflows

## License

This project is for educational purposes. Check individual dependencies for their respective licenses.