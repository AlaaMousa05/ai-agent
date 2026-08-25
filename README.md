# AI Agent
 
An AI coding agent built with Python that understands a user's request and automatically calls a set of tools (functions) to work with files and execute Python code, through an OpenAI-compatible API (via [OpenRouter](https://openrouter.ai/)).
 
The agent runs in a loop: it sends the user's request to the model, and if the model needs to call a specific tool (such as reading or executing a file), the agent runs it locally and feeds the result back to the model — this repeats until a final answer is reached or a maximum number of iterations is hit.
 
## Features
 
- **Full function-calling loop** with the language model (up to 20 iterations before stopping automatically).
- **Four core tools** used by the agent:
  - `get_files_info(directory)` — lists files and directories inside a given path.
  - `get_file_content(file_path)` — reads a file's content (truncated after 10,000 characters).
  - `write_file(file_path, content)` — creates/overwrites a file.
  - `run_python_file(file_path, args)` — executes a Python file and returns its output (stdout/stderr).
- **Sandboxing against directory escape**: every tool verifies that the requested path stays inside the working directory (`working_directory`) and cannot reach files outside it.
- **Verbose mode** (`--verbose`) to print details of every tool call and the arguments used.
- **Sample Calculator project** inside `calculator/`, used as the default working directory the agent inspects and modifies.
## Requirements
 
- Python `3.14` or newer (set in `.python-version` and `pyproject.toml`).
- [uv](https://docs.astral.sh/uv/) for package and dependency management (the project uses `uv.lock`).
- An API key from [OpenRouter](https://openrouter.ai/).
## Installation
 
```bash
git clone https://github.com/AlaaMousa05/ai-agent.git
cd ai-agent
uv sync
```
 
## Configuration
 
Create a `.env` file in the project root with:
 
```env
OPENROUTER_API_KEY=your_api_key_here
OPENROUTER_MODEL_ID=gpt-4o-mini
```
 
- `OPENROUTER_API_KEY`: **required** — the program will stop immediately without it.
- `OPENROUTER_MODEL_ID`: optional, defaults to `gpt-4o-mini`.
## Usage
 
```bash
uv run main.py "give the agent any task here"
```
 
Example:
 
```bash
uv run main.py "explain the content of pkg/calculator.py"
```
 
To see the details of each tool call while it runs, use `--verbose`:
 
```bash
uv run main.py "fix any bug in calculator.py" --verbose
```
 
By default, all of the agent's operations (reading/writing/executing files) are confined to the `./calculator` directory, as configured in `call_function.py`.
 
## Running tests
 
The project includes a test file for each tool:
 
```bash
uv run test_get_files_info.py
uv run test_get_file_content.py
uv run test_write_file.py
uv run test_run_python_file.py
```
 
## Project structure
 
```
.
├── main.py               # Entry point: the conversation loop with the model and tool calls
├── call_function.py      # Dispatches tool calls to the right function
├── prompts.py             # The base system prompt
├── functions/             # Each tool's implementation and its schema
│   ├── get_files_info.py
│   ├── get_file_content.py
│   ├── write_file.py
│   └── run_python_file.py
├── calculator/             # Sample project (working directory) the agent interacts with
│   ├── main.py
│   └── pkg/
│       ├── calculator.py
│       └── render.py
└── test_*.py               # Tests for each tool
```
 
## Tech stack
 
- **Python 3.14+**
- **openai** (SDK) — used only as an API-compatible client; requests actually go to OpenRouter.
- **python-dotenv** to load environment variables from `.env`.
- **uv** for virtual environment and dependency management.
## Notes
 
- The agent loop caps out at 20 iterations; after that, the program stops with an error message if no final answer was reached.
- `functions/more_functions.py` contains alternate/simpler versions of some tool definitions and is not currently used by `call_function.py`.
