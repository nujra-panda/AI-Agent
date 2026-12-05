# AI-Agent

A lightweight Python coding agent built with `uv`, the OpenAI client SDK (configured with OpenRouter), and sandboxed file and execution tools scoped to a working directory (`./calculator`).

## Project Structure

```text
├── calculator/           # Sample target app and test suite
├── functions/
│   ├── get_files_info.py
│   ├── get_file_content.py
│   ├── write_file.py
│   └── run_python_file.py
├── call_function.py      # Tool schemas, function registry, and dispatcher
├── config.py             # Shared settings (e.g., MAX_CHARS)
├── prompts.py            # System prompt for the agent
├── main.py               # CLI entry point and 20-step agent loop
└── test_*.py             # Manual verification scripts for each tool
```

## Setup

1. Install dependencies with `uv`:

   ```bash
   uv sync
   ```

2. Add your API key to a `.env` file in the project root:

   ```env
   OPENROUTER_API_KEY=your_api_key_here
   ```

## Usage

Run the agent with a prompt:

```bash
uv run main.py "Explain how the calculator renders results to the console."
```

Enable verbose logging to inspect tool calls, arguments, tool outputs, and token usage:

```bash
uv run main.py --verbose "list the files in the pkg directory"
```

## Tools & Guardrails

* **Path validation:** Every tool resolves paths against an allowed `working_directory` (`./calculator`) using `os.path.abspath`, `os.path.normpath`, and `os.path.commonpath` to block path traversal outside the workspace.
* **File & execution limits:** `get_file_content` truncates large outputs at `MAX_CHARS` (`10_000`), and `run_python_file` runs `.py` scripts in a subprocess with a 30-second timeout.
* **Agent loop:** `main.py` iterates up to 20 turns, appending assistant messages and `tool` responses until the model returns a final text answer.
