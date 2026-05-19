# MCP Server for Modulo

## Description

This repository contains a simple MCP (Model Context Protocol) server that can be used with Modulo to extend its capabilities.

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd mcp-server
   ```

2. **Create a virtual environment**:
   ```bash
   python3 -m venv .venv
   ```

3. **Activate the virtual environment**:
   On macOS/Linux:
   ```bash
   source .venv/bin/activate
   ```
   On Windows:
   ```bash
   .venv\Scripts\activate
   ```

4. **Install dependencies**:
   ```bash
   pip install fastmcp
   ```

## Usage

1. **Start the MCP server**:
   ```bash
   python server.py
   ```

2. **Configure Modulo to use this server**:
   Create or edit `mcp.json` in your Modulo directory:
   ```json
   {
       "mcpServers": {
           "my-local-modulo-server": {
               "command": "/path/to/mcp-server/.venv/bin/python",
               "args": [
                   "/path/to/mcp-server/server.py"
               ]
           }
       }
   }
   ```

3. **Connect from Modulo**:
   In Modulo, you should now be able to use the tools exposed by this server.