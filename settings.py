"""
OpenAI Chat Completions API Settings

All LLM parameters are configured here as constants.
Only the OPENAI_API_KEY is loaded from environment variables.
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# ============================================================
# API CONFIGURATION
# ============================================================
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# ============================================================
# MODEL CONFIGURATION
# ============================================================
MODEL = "gpt-4o"  # The model to use (gpt-4o, gpt-4o-mini, gpt-4-turbo, etc.)

# ============================================================
# SAMPLING PARAMETERS
# ============================================================
TEMPERATURE = 0.7
# Range: 0.0 to 2.0
# Controls randomness in responses
# 0.0 = Deterministic, focused, consistent
# 0.7 = Balanced (recommended for most tasks)
# 1.5-2.0 = Creative, diverse, unpredictable

TOP_P = 1.0
# Range: 0.0 to 1.0 (nucleus sampling)
# Alternative to temperature for controlling randomness
# 0.1 = Very focused, top 10% probability mass
# 1.0 = Consider all possible tokens
# Best Practice: Use temperature OR top_p, not both

MAX_TOKENS = 500
# Maximum number of tokens to generate in the response
# Controls response length and helps manage costs
# Set lower for concise responses, higher for detailed ones

# ============================================================
# PENALTY PARAMETERS (Control repetition and diversity)
# ============================================================
FREQUENCY_PENALTY = 0.0
# Range: -2.0 to 2.0
# Penalizes tokens based on their frequency in the text so far
# Positive values decrease likelihood of repeating the same line verbatim
# 0.0 = No penalty
# 0.5 = Moderate penalty, reduces repetition
# 1.0 = Strong penalty, actively avoids repetition

PRESENCE_PENALTY = 0.0
# Range: -2.0 to 2.0
# Penalizes tokens based on whether they appear in the text so far
# Positive values encourage the model to talk about new topics
# 0.0 = No penalty
# 0.5 = Moderate penalty, encourages topic diversity
# 1.0 = Strong penalty, actively seeks new topics

# ============================================================
# RESPONSE CONTROL PARAMETERS
# ============================================================
N = 1
# Number of chat completion choices to generate
# Set to 2 or more to get multiple alternative responses
# Note: Costs multiply by the number of choices

STREAM = False
# Whether to stream back partial progress as server-sent events
# True = Responses arrive incrementally (good for UIs)
# False = Wait for complete response (simpler to handle)

STOP = None
# Sequences where the API will stop generating further tokens
# Can be a string or list of up to 4 sequences
# Example: ["END", "\n\n", "###"]
# None = No stop sequences

# ============================================================
# ADVANCED CONTROL PARAMETERS
# ============================================================
SEED = None
# Integer seed for deterministic sampling
# Use the same seed to get more consistent outputs across requests
# None = Non-deterministic (different each time)
# Example: 12345

LOGPROBS = False
# Whether to return log probabilities of output tokens
# Useful for understanding model confidence
# Requires additional processing

TOP_LOGPROBS = None
# Range: 0 to 20
# Number of most likely tokens to return at each position
# Only works when logprobs=True
# None = No top logprobs

LOGIT_BIAS = None
# Dictionary mapping token IDs to bias values (-100 to 100)
# Modify the likelihood of specified tokens appearing
# Example: {12345: 10, 67890: -10}
# None = No bias applied

USER = None
# A unique identifier representing your end-user
# Helps OpenAI monitor and detect abuse
# Example: "user-12345"
# None = No user tracking

# ============================================================
# FUNCTION CALLING & TOOLS
# ============================================================
TOOLS = None
# List of tools the model may call
# Enables function calling capabilities
# Example: [{"type": "function", "function": {"name": "get_weather", ...}}]
# None = No tools available

TOOL_CHOICE = None
# Controls which (if any) tool is called by the model
# Options: "none" | "auto" | "required" | {"type": "function", "function": {"name": "my_function"}}
# None = Default behavior (auto)

# ============================================================
# RESPONSE FORMAT (Structured outputs)
# ============================================================
RESPONSE_FORMAT = None
# Specify the format of the output
# Options:
#   None = Default text output
#   {"type": "text"} = Explicit text output
#   {"type": "json_object"} = Forces valid JSON output
# Note: When using JSON mode, you must also instruct the model to produce JSON

# ============================================================
# PRESET CONFIGURATIONS
# ============================================================

# Creative Writing Configuration
CREATIVE_CONFIG = {
    "temperature": 1.2,
    "top_p": 0.95,
    "frequency_penalty": 0.7,
    "presence_penalty": 0.8,
    "max_tokens": 1000,
}

# Factual/Analytical Configuration
FACTUAL_CONFIG = {
    "temperature": 0.2,
    "top_p": 0.9,
    "frequency_penalty": 0.0,
    "presence_penalty": 0.0,
    "max_tokens": 500,
}

# Conversational Configuration
CONVERSATIONAL_CONFIG = {
    "temperature": 0.7,
    "top_p": 1.0,
    "frequency_penalty": 0.3,
    "presence_penalty": 0.3,
    "max_tokens": 300,
}

# Code Generation Configuration
CODE_CONFIG = {
    "temperature": 0.0,
    "top_p": 1.0,
    "frequency_penalty": 0.0,
    "presence_penalty": 0.0,
    "max_tokens": 2000,
}


def get_chat_completion_params(include_none=False):
    """
    Returns a dictionary of all chat completion parameters.
    Use this function to get the current configuration.

    Args:
        include_none: If False (default), filters out parameters with None values

    Returns:
        Dictionary of parameters ready to unpack with **params
    """
    params = {
        "model": MODEL,
        "temperature": TEMPERATURE,
        "max_tokens": MAX_TOKENS,
        "top_p": TOP_P,
        "frequency_penalty": FREQUENCY_PENALTY,
        "presence_penalty": PRESENCE_PENALTY,
        "n": N,
        "stream": STREAM,
        "stop": STOP,
        "logprobs": LOGPROBS,
        "top_logprobs": TOP_LOGPROBS,
        "logit_bias": LOGIT_BIAS,
        "user": USER,
        "seed": SEED,
        "tools": TOOLS,
        "tool_choice": TOOL_CHOICE,
        "response_format": RESPONSE_FORMAT,
    }

    # Filter out None values unless explicitly requested
    if not include_none:
        params = {k: v for k, v in params.items() if v is not None}

    return params


def get_preset_config(preset_name):
    """
    Get a preset configuration by name.

    Args:
        preset_name: One of "creative", "factual", "conversational", "code"

    Returns:
        Dictionary of parameters for the preset
    """
    presets = {
        "creative": CREATIVE_CONFIG,
        "factual": FACTUAL_CONFIG,
        "conversational": CONVERSATIONAL_CONFIG,
        "code": CODE_CONFIG,
    }
    return presets.get(preset_name.lower(), get_chat_completion_params())
