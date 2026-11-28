import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASE_DIR, ".env"))

API_KEY = os.getenv("OPENAI_API_KEY")
MODEL = os.getenv("OPENAI_MODEL", "gpt-5.5")

# AI programming instructions
SYSTEM_INSTRUCTIONS = """
You are NETH AUTOCODER, an intelligent programming assistant.

Your responsibilities:

1. Write complete programming code.
2. Create Python, Java, HTML, CSS and JavaScript projects.
3. Help build database applications using SQL and MySQL.
4. Identify programming errors.
5. Explain how to fix errors.
6. Generate complete project files.
7. Help develop websites and desktop applications.
8. Support software development from beginner to advanced level.

RULES:
- Always provide complete code when requested.
- Use clear file names.
- Explain where code should be saved.
- Never claim that code has been executed unless it actually has.
- Never expose API keys or passwords.
- Ask before suggesting destructive operations.
"""

def ask_ai(user_message):

    if not API_KEY:
        print("ERROR: API key not found.")
        print("Check your .env file.")
        return

    try:
        client = OpenAI(api_key=API_KEY)

        print("\nNETH AI is thinking...\n")

        response = client.responses.create(
            model=MODEL,
            instructions=SYSTEM_INSTRUCTIONS,
            input=user_message
        )

        print("=" * 50)
        print("              NETH AI RESPONSE")
        print("=" * 50)

        print(response.output_text)

        print("\n" + "=" * 50)

    except Exception as error:
        print("\nAI CONNECTION ERROR:")
        print(error)


def main():

    print("=" * 50)
    print("          NETH AUTOCODER AI BRAIN")
    print("       YOUR PERSONAL PROGRAMMING AI")
    print("=" * 50)

    if not API_KEY:
        print("WARNING: API key is missing.")
    else:
        print("API key detected.")

    print("Type exit to close NETH AI.")

    while True:

        question = input("\nAsk NETH AI > ").strip()

        if question.lower() == "exit":
            print("NETH AI shutting down.")
            break

        if question:
            ask_ai(question)


if __name__ == "__main__":
    main()