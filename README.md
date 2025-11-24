# OpenAI Chat Completions - Complete Parameter Guide

A comprehensive Python example demonstrating **ALL** available parameters in the OpenAI Chat Completions API, including temperature, penalties, and advanced features.

## Overview

This project showcases every parameter available in `chat.completions.create()` with a clean architecture:
- **settings.py**: All LLM parameters hardcoded in one place for easy configuration
- **.env**: Only the OpenAI API key (secure configuration)
- **main.py**: Working examples using all parameters

### Features
- Sampling controls (temperature, top_p, max_tokens)
- **Penalty parameters** (frequency_penalty, presence_penalty)
- Advanced features (logprobs, seed, logit_bias, tools, JSON mode)
- Preset configurations (creative, factual, conversational, code)

## Quick Start

### 1. Install uv (if needed)

```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### 2. Setup Environment

```bash
# Create and activate virtual environment
uv venv
source .venv/bin/activate  # Linux/macOS
# or
.venv\Scripts\activate     # Windows

# Install dependencies
uv pip install -r requirements.txt
```

### 3. Configure API Key

Create a `.env` file with your OpenAI API key:

```bash
cp .env.example .env
```

Edit `.env` and add your key:

```env
OPENAI_API_KEY=sk-proj-your-actual-api-key-here
```

### 4. Configure LLM Parameters

Edit `settings.py` to customize all LLM parameters:

```python
# Model configuration
MODEL = "gpt-4o"

# Sampling parameters
TEMPERATURE = 0.7
MAX_TOKENS = 500
TOP_P = 1.0

# Penalty parameters
FREQUENCY_PENALTY = 0.0
PRESENCE_PENALTY = 0.0

# And many more...
```

### 5. Run

```bash
python main.py
```

## Project Structure

```
openai_sdk/
├── settings.py         # All LLM parameters (edit these!)
├── .env               # API key only (create from .env.example)
├── .env.example       # Template
├── main.py           # Working examples
├── requirements.txt  # Dependencies
├── .gitignore       # Python gitignore
└── README.md        # This file
```

## Key Parameters in settings.py

**Sampling Controls:**
- `TEMPERATURE` (0.0-2.0): Controls randomness. Lower = deterministic, Higher = creative
- `TOP_P` (0.0-1.0): Alternative to temperature. Use one or the other
- `MAX_TOKENS`: Maximum response length

**Penalties** (reduce repetition):
- `FREQUENCY_PENALTY` (-2.0 to 2.0): Penalizes repeated words/phrases
- `PRESENCE_PENALTY` (-2.0 to 2.0): Encourages new topics

**Advanced:**
- `SEED`: Makes outputs more deterministic
- `N`: Generate multiple responses
- `RESPONSE_FORMAT`: Force JSON output
- `TOOLS`: Enable function calling
- `LOGPROBS`: Return token probabilities

## Using Preset Configurations

settings.py includes preset configurations for different use cases:

```python
# Creative writing
from settings import get_preset_config
params = get_preset_config("creative")
# temperature=1.2, frequency_penalty=0.7, presence_penalty=0.8

# Factual/analytical
params = get_preset_config("factual")
# temperature=0.2, no penalties

# Code generation
params = get_preset_config("code")
# temperature=0.0, deterministic

# Conversational
params = get_preset_config("conversational")
# temperature=0.7, moderate penalties
```

## Example Usage

### Basic with Settings

```python
from openai import OpenAI
import settings

client = OpenAI(api_key=settings.OPENAI_API_KEY)

response = client.chat.completions.create(
    model=settings.MODEL,
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Hello!"}
    ],
    temperature=settings.TEMPERATURE,
    max_tokens=settings.MAX_TOKENS,
    frequency_penalty=settings.FREQUENCY_PENALTY,
    presence_penalty=settings.PRESENCE_PENALTY
)

print(response.choices[0].message.content)
```

### Customizing Parameters

Simply edit `settings.py` and change the values:

```python
# For creative writing
TEMPERATURE = 1.2
FREQUENCY_PENALTY = 0.7
PRESENCE_PENALTY = 0.8

# For factual responses
TEMPERATURE = 0.2
FREQUENCY_PENALTY = 0.0
PRESENCE_PENALTY = 0.0
```

## Understanding Key Parameters

**Temperature** (0.0-2.0):
- `0.0`: Deterministic, always picks most likely token
- `0.7`: Balanced creativity (default, recommended)
- `1.5-2.0`: Highly creative, more randomness

**Frequency Penalty** (-2.0 to 2.0):
- Penalizes tokens based on how often they appear
- Prevents verbatim repetition of phrases
- `0.5`: Moderate reduction in repetition
- `1.0`: Strong penalty on repeated words

**Presence Penalty** (-2.0 to 2.0):
- Penalizes tokens based on whether they've appeared
- Encourages exploring new topics
- `0.6`: Moderate topic diversity
- `1.0`: Strong bias toward new tokens

## Cost Management

Monitor token usage in the response:

```python
print(f"Total tokens: {response.usage.total_tokens}")
```

**Current Pricing** (check [OpenAI Pricing](https://openai.com/pricing)):
- GPT-4o: ~$5 per 1M input tokens, ~$15 per 1M output tokens

## Troubleshooting

**Error: "OPENAI_API_KEY not found"**
- Create `.env` file: `cp .env.example .env`
- Add your key: `OPENAI_API_KEY=sk-proj-...`

**Want to change model behavior?**
- Edit `settings.py` directly
- All parameters are in one place

**Need different configs for different tasks?**
- Use preset configurations: `get_preset_config("creative")`
- Or create your own parameter combinations

## Resources

- [OpenAI API Reference](https://platform.openai.com/docs/api-reference/chat)
- [Get API Key](https://platform.openai.com/api-keys)
- [uv Documentation](https://github.com/astral-sh/uv)
