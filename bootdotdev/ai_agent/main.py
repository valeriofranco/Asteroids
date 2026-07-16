import os
import json
import argparse
import sys
from openai import OpenAI
from dotenv import load_dotenv
from prompt import system_prompt
from available_function import available_functions
from call_function import call_function

def main():

    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if api_key == None:
        raise RuntimeError ("Key not found")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    # Now we can access `args.user_prompt`
    
    
    messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": args.user_prompt},
    ]
    for i in range(20):
        response = client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            tools=available_functions,
        )

        message = response.choices[0].message
        messages.append(message)
        if message.tool_calls != None and message.tool_calls != "":
            for tool_call in message.tool_calls:
                result_message = call_function(tool_call, verbose=args.verbose)
                if not result_message["content"]:
                    raise Exception ("something went wrong, couldn't access function content")
                if args.verbose:
                    print(f"-> {result_message['content']}")
                messages.append(result_message)
        if message.tool_calls == None or message.tool_calls == "":
            break
        if i == 19 and message.tool_calls != None and message.tool_calls != "":
            print(f"Agent has not come to a final conclusion")
            sys.exit(1)



    
    if response.usage.prompt_tokens == None:
        raise RuntimeError("API request failed")
    if args.verbose == True:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")
    print("Response:")
    print(f"{response.choices[0].message.content}")


if __name__ == "__main__":
    main()
