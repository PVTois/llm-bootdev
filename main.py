import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from prompt import system_prompt
from call_function import available_functions


parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if not api_key:
	raise RuntimeError("API KEY not configured")


client = genai.Client(api_key=api_key)


response = client.models.generate_content(
model="gemini-2.5-flash",
contents=messages,
config=types.GenerateContentConfig(
tools=[available_functions],
system_instruction=system_prompt,
temperature=0),
)

if args.verbose:
	print(f"User prompt: {args.user_prompt}")
	if response.usage_metadata:
		print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
		print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
	else:
		raise RuntimeError("Failed to retrieve usage metadata")

if response.function_calls:
	for call in response.function_calls:
		print(f"Calling function: {call.name}({call.args})")
else:
	print("Response:")
	print(response.text)
