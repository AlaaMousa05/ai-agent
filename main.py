import argparse
import os
import json

from dotenv import load_dotenv
from openai import OpenAI

from call_function import available_functions, call_function


parser = argparse.ArgumentParser()
parser.add_argument("user_prompt", type=str)
parser.add_argument("--verbose", action="store_true")

args = parser.parse_args()


load_dotenv()

api_key = os.environ.get("OPENROUTER_API_KEY")
model_id = os.environ.get("OPENROUTER_MODEL_ID", "gpt-4o-mini")

if api_key is None:
    raise RuntimeError("OPENROUTER_API_KEY not found")


client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)


system_prompt = """
You are an autonomous AI coding agent.

CRITICAL RULES:
- You MUST call tools correctly with ALL required arguments.
- NEVER mix code inside tool arguments.
- NEVER hallucinate missing parameters.
- ALWAYS inspect files before editing them.
- ALWAYS use read tools before write tools.
- ALWAYS pass valid JSON arguments only.

TOOLS:
- get_files_info(directory)
- get_file_content(file_path)
- write_file(file_path, content)
- run_python_file(file_path, args optional)

WORKFLOW:
1. Inspect files
2. Understand problem
3. Fix using write_file
4. Run tests using run_python_file
5. Repeat until correct

All paths are relative to working directory.
"""


messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": args.user_prompt},
]


for _ in range(20):

    response = client.chat.completions.create(
        model=model_id,
        messages=messages,
        tools=available_functions,
    )

    if response.usage is None:
        raise RuntimeError("No usage information returned from API")

    message = response.choices[0].message

    messages.append(message)

    if message.tool_calls:

        for tool_call in message.tool_calls:

            result_message = call_function(
                tool_call,
                args.verbose,
            )

            if not result_message["content"]:
                raise RuntimeError("Function returned empty content")

            if args.verbose:
                print(f"-> {result_message['content']}")

            messages.append(result_message)

    else:
        print("Final response:")
        print(message.content)
        break

else:
    print("Error: Maximum number of iterations reached")
    raise SystemExit(1)