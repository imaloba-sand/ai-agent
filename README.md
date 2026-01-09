# AI Agent

A simple AI coding agent built with Google's Gemini API that can autonomously analyze, debug, and fix code through iterative function calls and conversation loops.

## Features

### Core Capabilities

| Feature | Description | Security |
|---------|-------------|----------|
| **File Operations** | Read, write, and list files/directories | Sandboxed to working directory |
| **Code Execution** | Run Python scripts with arguments | 30-second timeout protection |
| **Autonomous Debugging** | Identify and fix bugs independently | Validates changes with tests |
| **Iterative Problem Solving** | Multi-step reasoning with feedback loops | 20-iteration limit prevents infinite loops |

### Function Library

The agent has access to four core functions:

- `get_files_info(directory)` - Lists directory contents with metadata
- `get_file_content(file_path)` - Reads file contents (auto-truncates at 10KB)
- `write_file(file_path, content)` - Creates/overwrites files safely
- `run_python_file(file_path, args)` - Executes Python scripts with optional arguments

## Installation

### Prerequisites

- Python 3.8+
- [uv](https://github.com/astral-sh/uv) package manager
- Google AI Studio API key

### Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/imaloba-sand/ai-agent
   cd ai-agent
   ```

2. **Install dependencies**
   ```bash
   uv sync
   ```

3. **Configure environment**
   ```bash
   # Create .env file
   echo "GEMINI_API_KEY='your_api_key_here'" > .env
   ```

4. **Get your API key**
   - Visit [Google AI Studio](https://aistudio.google.com/)
   - Click "Create API Key"
   - Copy the key to your `.env` file

## Usage

### Basic Commands

```bash
# Ask the agent to analyze code
uv run main.py "How does the calculator work?"

# Request bug fixes
uv run main.py "Fix the bug: 3 + 7 * 2 shouldn't be 20"

# Get verbose output with detailed steps
uv run main.py "List all files and show their contents" --verbose
```

### Example Workflows

#### **Code Analysis**
```bash
uv run main.py "Explain how the calculator renders results to the console"
```

The agent will:
1. List directory contents
2. Read relevant source files
3. Analyze the rendering logic
4. Provide a comprehensive explanation

#### **Autonomous Bug Fixing**
```bash
uv run main.py "The calculator gives wrong results for operator precedence"
```

The agent will:
1. Reproduce the issue by running tests
2. Analyze the code to identify root cause
3. Apply targeted fixes
4. Verify the solution works correctly

## Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `GEMINI_API_KEY` | Your Google AI Studio API key | Yes |

### System Prompt

The agent's behavior is controlled by the system prompt in `prompts.py`. Key instructions include:

- **Methodical debugging**: Follow systematic steps for problem-solving
- **Safety first**: Always test changes and make minimal fixes
- **Security boundaries**: All operations restricted to working directory

## Security Features

### Path Validation
All file operations use `os.path.commonpath()` to ensure paths remain within the designated working directory.

### Execution Limits
- **Timeout**: Python execution limited to 30 seconds
- **Iterations**: Conversation loops capped at 20 iterations
- **File size**: Content reading truncated at 10,000 characters

### Error Handling
Comprehensive exception handling with descriptive error messages for all function calls.

## API Usage

### Token Management
The agent monitors token consumption and displays usage with `--verbose` flag:

```bash
User prompt: Fix the calculator bug
Prompt tokens: 245
Response tokens: 156
```

## Testing

Run the test suite:

```bash
# Test individual functions
uv run test_get_files_info.py
uv run test_get_file_content.py
uv run test_write_file.py
uv run test_run_python_file.py

# Test the calculator example
cd calculator && python tests.py
```

## Examples

### Simple File Operations
```bash
# List current directory
uv run main.py "What files are in the current directory?"

# Read a specific file
uv run main.py "Show me the contents of calculator/main.py"

# Create a new file
uv run main.py "Write 'Hello World' to greeting.txt"
```

### More Code Analysis
```bash
# Analyze code structure
uv run main.py "Analyze the calculator's error handling approach"

# Run tests and interpret results
uv run main.py "Run the calculator tests and explain any failures"

# Code quality review
uv run main.py "Review the calculator code for potential improvements"
```

## License

This project is for **educational purposes only**. The agent can execute arbitrary code - use with caution and never in production environments.

---

*Built with [Google Gemini API](https://ai.google.dev/) and the [google-genai](https://pypi.org/project/google-generativeai/) Python library.*