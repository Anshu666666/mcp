# MCP (Model Context Protocol) Setup with NVIDIA NeMoTron

This project demonstrates the integration of NVIDIA's NeMoTron large language model with the Model Context Protocol (MCP) framework, enabling seamless interaction with various tools and services through standardized interfaces.

## Overview

The Model Context Protocol (MCP) is an open protocol that enables AI models to securely connect to external tools and data sources. This setup configures multiple MCP servers to extend the capabilities of the NVIDIA NeMoTron model, allowing it to perform web automation, file system operations, and GitHub interactions.

## NVIDIA NeMoTron Model

**NVIDIA NeMoTron** is a family of large language models developed by NVIDIA as part of their NeMo framework. NeMoTron models are designed for high-performance natural language processing tasks and are optimized for deployment on NVIDIA hardware.

### Key Features of NeMoTron:
- **Scalability**: Built to handle large-scale language tasks with billions of parameters
- **Efficiency**: Optimized for inference on NVIDIA GPUs and TensorRT
- **Versatility**: Supports multiple languages and can be fine-tuned for specific domains
- **Integration**: Seamlessly integrates with NVIDIA's AI ecosystem and tools

### Model Capabilities:
- Natural language understanding and generation
- Code generation and analysis
- Multi-turn conversations
- Task-oriented dialogue
- Integration with external tools via MCP

## MCP Servers Configuration

This setup includes three MCP servers, each providing specialized functionality:

### 1. Playwright Server (`@playwright/mcp@latest`)
**Purpose**: Web automation and browser control
- Enables the model to interact with web pages programmatically
- Supports automated testing, web scraping, and UI interaction
- Provides tools for:
  - Browser navigation and control
  - Element selection and manipulation
  - Screenshot capture
  - Form filling and submission
  - Page content extraction

### 2. Filesystem Server (`@modelcontextprotocol/server-filesystem`)
**Purpose**: Local file system operations
- Allows secure access to the local file system
- Provides tools for:
  - File reading and writing
  - Directory listing and navigation
  - File metadata retrieval
  - Search operations within files
- Configured to work in the current directory (".")

### 3. GitHub Server (`@modelcontextprotocol/server-github`)
**Purpose**: GitHub API integration
- Enables interaction with GitHub repositories and services
- Requires a GitHub Personal Access Token for authentication
- Provides tools for:
  - Repository management
  - Issue tracking and management
  - Pull request operations
  - Code search and analysis
  - Repository statistics and insights

## Project Structure

```
mcp/
├── mcp.json          # MCP server configuration
├── test.py           # Python test script demonstrating MCP usage
└── README.md         # This documentation file
```

## Configuration

### MCP Server Setup (`mcp.json`)
The `mcp.json` file defines the MCP servers and their configurations:

```json
{
  "mcpServers": {
    "playwright": {
      "command": "npx",
      "args": ["-y", "@playwright/mcp@latest"]
    },
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "."]
    },
    "github": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-github"],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "<YOUR_TOKEN_HERE>"
      }
    }
  }
}
```

### Environment Setup
1. **GitHub Token**: Replace `<YOUR_TOKEN_HERE>` with a valid GitHub Personal Access Token
2. **Dependencies**: Ensure Node.js and npm are installed for npx commands
3. **Python Environment**: Set up Python environment for the test script

## Test Script (`test.py`)

The `test.py` file demonstrates how to use the MCP setup with the NVIDIA NeMoTron model:

### Key Components:
- **MCPAgent and MCPClient**: Core classes for MCP communication
- **LangChain Integration**: Uses `langchain_openai` for model interaction
- **Tool Sanitization**: Custom wrapper to clean and validate tool arguments
- **Async Operations**: Built with asyncio for concurrent tool execution

### Features Demonstrated:
- Secure tool argument sanitization
- Integration with GitHub tools (list_issues example)
- Error handling and logging
- Type coercion for MCP tool schemas

## Usage

### Prerequisites
- Node.js and npm installed
- Python 3.8+ with required packages
- GitHub Personal Access Token
- NVIDIA NeMoTron model access

### Running the Test
1. Configure your GitHub token in `mcp.json`
2. Install Python dependencies:
   ```bash
   pip install langchain-openai python-dotenv mcp-use
   ```
3. Run the test script:
   ```bash
   python test.py
   ```

### MCP Server Startup
The MCP servers are automatically started when the MCP client connects, using the configurations defined in `mcp.json`.

## Security Considerations

- **Token Management**: Store GitHub tokens securely, never commit to version control
- **File System Access**: The filesystem server is restricted to the current directory
- **Tool Validation**: The sanitization wrapper ensures safe tool argument passing
- **Network Security**: Ensure secure connections when using external APIs

## Benefits of This Setup

1. **Extended AI Capabilities**: NeMoTron can now perform complex tasks beyond text generation
2. **Standardized Interfaces**: MCP provides consistent tool integration patterns
3. **Modular Architecture**: Easy to add or remove servers as needed
4. **Secure Operations**: Controlled access to external resources
5. **Developer Friendly**: Clear configuration and testing framework

## Future Enhancements

- Add more MCP servers for additional functionality
- Implement model fine-tuning for specific use cases
- Add monitoring and logging for production deployments
- Create web interface for easier interaction
- Implement caching for improved performance

## Contributing

When contributing to this project:
1. Follow the existing code structure and patterns
2. Add appropriate documentation for new features
3. Test thoroughly with the provided test script
4. Ensure security best practices are maintained

## License

This project is configured for use with NVIDIA NeMoTron and MCP servers. Please refer to the respective licenses for NVIDIA NeMo, MCP, and individual server components.