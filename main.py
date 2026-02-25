import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse



parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("prompt", type=str, help="User prompt, surround with quotes")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()
messages = [types.Content(role="user", parts=[types.Part(text=args.prompt)])]



load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key == None:
    raise RuntimeError('No key found.')


client = genai.Client(api_key=api_key)

response = client.models.generate_content(
    model="gemini-2.5-flash", contents=messages
)

if response.usage_metadata == None:
    raise RuntimeError("Potential API call error: response metadata empty")
else:
    pass

if args.verbose is True:


    print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
    print(f"User prompt: {args.prompt}")
    print(response.text)

else:
    print(response.text)