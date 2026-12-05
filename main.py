from multiprocessing.pool import RUN
import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse
from prompts import system_prompt


def main():

    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")

    if (api_key == None):
        raise RuntimeError("No API key")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
    )
    usage = response.usage
    if not usage:
        raise RunTimeError("Usage object is null, Maybe API Request failed.")

    if args.verbose:
        print("User prompt: ", args.user_prompt)
        print("Prompt tokens: ", usage.prompt_tokens)
        print("Response tokens: ", usage.completion_tokens)

    print(response.choices[0].message.content)

if __name__ == "__main__":
    main()
