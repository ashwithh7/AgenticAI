import os
import sys
import argparse
# pyrefly: ignore [missing-import]
from dotenv import load_dotenv
# pyrefly: ignore [missing-import]
from google import genai
# pyrefly: ignore [missing-import]
from google.genai.errors import APIError

def initialize_client() -> genai.Client:
    """Loads environment variables and initializes the Gemini Client."""
    # Load environment variables from .env if present
    load_dotenv()

    # The google-genai SDK automatically looks for the GEMINI_API_KEY environment variable.
    # We will verify it is set here to provide a clean, helpful error message.
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("Error: GEMINI_API_KEY environment variable not found.", file=sys.stderr)
        print("Please copy .env.example to .env and set your API key, or export it in your shell:", file=sys.stderr)
        print("  Windows (PowerShell): $env:GEMINI_API_KEY='your_key_here'", file=sys.stderr)
        print("  Linux/macOS: export GEMINI_API_KEY='your_key_here'", file=sys.stderr)
        sys.exit(1)

    # Initialize the client. Under the hood, it picks up GEMINI_API_KEY automatically.
    return genai.Client()

def generate_text(client: genai.Client, model: str, prompt: str, stream: bool = True):
    """Generates content using the Gemini client."""
    print(f"\n--- Model: {model} ---")
    print(f"Prompt: {prompt}\n")
    print("Response: ", end="")

    try:
        if stream:
            # Using streaming response for a typing effect
            response = client.models.generate_content_stream(
                model=model,
                contents=prompt,
            )
            for chunk in response:
                print(chunk.text, end="", flush=True)
            print() # Print final newline
        else:
            # Standard single block response
            response = client.models.generate_content(
                model=model,
                contents=prompt,
            )
            print(response.text)
    except APIError as e:
        print(f"\nAPI Error: {e}", file=sys.stderr)
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}", file=sys.stderr)

def main():
    parser = argparse.ArgumentParser(description="Connect and prompt the Gemini API using google-genai SDK.")
    parser.add_argument("prompt", type=str, nargs="?", help="The prompt to send to the Gemini model.")
    parser.add_argument("--model", type=str, default="gemini-flash-latest", 
                        help="Gemini model to use (default: gemini-flash-latest).")
    parser.add_argument("--no-stream", action="store_true", help="Disable streaming responses.")

    args = parser.parse_args()

    client = initialize_client()

    # If prompt is provided as argument, execute it and exit
    if args.prompt:
        generate_text(client, args.model, args.prompt, stream=not args.no_stream)
    else:
        # Interactive mode
        print("Gemini API Interactive CLI")
        print("Type 'exit' or 'quit' to end the session.")
        print(f"Using model: {args.model}")
        print("-" * 30)
        
        while True:
            try:
                prompt = input("\nAsk Gemini > ").strip()
                if not prompt:
                    continue
                if prompt.lower() in ("exit", "quit"):
                    print("Goodbye!")
                    break
                generate_text(client, args.model, prompt, stream=not args.no_stream)
            except (KeyboardInterrupt, EOFError):
                print("\nGoodbye!")
                break

if __name__ == "__main__":
    main()
