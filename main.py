"""
OpenAI Chat Completions API - Complete Parameter Example

This script demonstrates the use of ALL available parameters in the
chat.completions.create() method, including penalty parameters.

All LLM parameters are configured in settings.py.
Only the API key is loaded from the .env file.
"""

from openai import OpenAI
import settings

# Initialize the OpenAI client
client = OpenAI(api_key=settings.OPENAI_API_KEY)


def chat_completion_full_parameters():
    """
    Demonstrates chat completion with ALL available parameters including penalties.
    """

    # Define the conversation messages
    messages = [
        {
            "role": "system",
            "content": "You are a helpful assistant that provides concise and professional responses."
        },
        {
            "role": "user",
            "content": "Explain the concept of AI temperature in one sentence."
        }
    ]

    try:
        # Get all parameters from settings and make the API call
        params = settings.get_chat_completion_params()
        response = client.chat.completions.create(
            messages=messages,
            **params
        )

        # ============================================================
        # PROCESS AND DISPLAY THE RESPONSE
        # ============================================================
        print("\n" + "="*60)
        print("OPENAI API RESPONSE")
        print("="*60 + "\n")

        # Main response content
        print("Response Content:")
        print("-" * 60)
        print(response.choices[0].message.content)
        print()

        # Response metadata
        print("Response Metadata:")
        print("-" * 60)
        print(f"Model: {response.model}")
        print(f"Finish Reason: {response.choices[0].finish_reason}")
        print(f"Prompt Tokens: {response.usage.prompt_tokens}")
        print(f"Completion Tokens: {response.usage.completion_tokens}")
        print(f"Total Tokens: {response.usage.total_tokens}")

        # If multiple choices were requested (n > 1)
        if len(response.choices) > 1:
            print(f"\nTotal Choices Generated: {len(response.choices)}")
            for i, choice in enumerate(response.choices[1:], start=2):
                print(f"\nAlternative Response #{i}:")
                print("-" * 60)
                print(choice.message.content)

        print("\n" + "="*60 + "\n")

        return response

    except Exception as e:
        print(f"An error occurred: {e}")
        return None


def chat_completion_with_penalties_demo():
    """
    Demonstrates the effect of penalty parameters on reducing repetition.
    """

    messages = [
        {
            "role": "system",
            "content": "You are a creative writer."
        },
        {
            "role": "user",
            "content": "Write three interesting facts about artificial intelligence."
        }
    ]

    try:
        print("\n" + "="*60)
        print("DEMO: Using Frequency and Presence Penalties")
        print("="*60 + "\n")

        # Use creative preset config with custom penalties
        params = settings.get_chat_completion_params()
        params.update({
            "temperature": 0.8,
            "max_tokens": 300,
            "frequency_penalty": 0.5,  # Reduce word/phrase repetition
            "presence_penalty": 0.6,   # Encourage topic diversity
        })

        response = client.chat.completions.create(
            messages=messages,
            **params
        )

        print("Response with Penalties Applied:")
        print("-" * 60)
        print(response.choices[0].message.content)
        print("\n" + "="*60 + "\n")

        return response

    except Exception as e:
        print(f"An error occurred: {e}")
        return None


def display_settings():
    """Display current LLM configuration from settings.py"""
    print("\n" + "="*60)
    print("CURRENT LLM CONFIGURATION (from settings.py)")
    print("="*60)
    print(f"Model: {settings.MODEL}")
    print(f"Temperature: {settings.TEMPERATURE}")
    print(f"Max Tokens: {settings.MAX_TOKENS}")
    print(f"Top P: {settings.TOP_P}")
    print(f"Frequency Penalty: {settings.FREQUENCY_PENALTY}")
    print(f"Presence Penalty: {settings.PRESENCE_PENALTY}")
    print(f"N (responses): {settings.N}")
    print(f"Stream: {settings.STREAM}")
    print(f"Stop: {settings.STOP}")
    print(f"Seed: {settings.SEED}")
    print("="*60 + "\n")


if __name__ == "__main__":
    # Check if API key is set
    if not settings.OPENAI_API_KEY:
        print("ERROR: OPENAI_API_KEY not found in environment variables.")
        print("Please create a .env file with your API key.")
        print("See .env.example for reference.")
        exit(1)

    # Display current configuration
    print("\n🤖 OpenAI Chat Completions - Full Parameter Example\n")
    display_settings()

    # Example 1: Full parameter demonstration
    chat_completion_full_parameters()

    # Example 2: Penalties demonstration
    chat_completion_with_penalties_demo()

    print("✅ Demo completed successfully!")
