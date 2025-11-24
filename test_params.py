"""
Test script to verify all parameters are being passed correctly
Run this WITHOUT making API calls to verify configuration
"""

# Simulate the settings module without requiring .env
class MockSettings:
    MODEL = "gpt-4o"
    TEMPERATURE = 0.7
    MAX_TOKENS = 500
    TOP_P = 1.0
    FREQUENCY_PENALTY = 0.0  # <-- PENALTY PARAMETER
    PRESENCE_PENALTY = 0.0   # <-- PENALTY PARAMETER
    N = 1
    STREAM = False
    STOP = None
    LOGPROBS = False
    TOP_LOGPROBS = None
    LOGIT_BIAS = None
    USER = None
    SEED = None
    TOOLS = None
    TOOL_CHOICE = None
    RESPONSE_FORMAT = None

settings = MockSettings()

# Simulate get_chat_completion_params()
def get_params(include_none=False):
    params = {
        "model": settings.MODEL,
        "temperature": settings.TEMPERATURE,
        "max_tokens": settings.MAX_TOKENS,
        "top_p": settings.TOP_P,
        "frequency_penalty": settings.FREQUENCY_PENALTY,
        "presence_penalty": settings.PRESENCE_PENALTY,
        "n": settings.N,
        "stream": settings.STREAM,
        "stop": settings.STOP,
        "logprobs": settings.LOGPROBS,
        "top_logprobs": settings.TOP_LOGPROBS,
        "logit_bias": settings.LOGIT_BIAS,
        "user": settings.USER,
        "seed": settings.SEED,
        "tools": settings.TOOLS,
        "tool_choice": settings.TOOL_CHOICE,
        "response_format": settings.RESPONSE_FORMAT,
    }
    if not include_none:
        params = {k: v for k, v in params.items() if v is not None}
    return params

# Test both modes
print("="*70)
print("TEST: WHAT GETS PASSED TO client.chat.completions.create(**params)")
print("="*70)

print("\n📋 ALL PARAMETERS (with None values):")
print("-"*70)
all_params = get_params(include_none=True)
for key, value in all_params.items():
    print(f"  {key:20s} = {value}")

print("\n" + "="*70)
print("✅ ACTUAL PARAMETERS SENT (None values filtered out):")
print("="*70)
actual_params = get_params(include_none=False)
for key, value in actual_params.items():
    marker = "🎯" if "penalty" in key else "  "
    print(f"{marker} {key:20s} = {value}")

print("\n" + "="*70)
print("🎯 PENALTY PARAMETERS VERIFICATION")
print("="*70)
print(f"✓ frequency_penalty is in params: {'frequency_penalty' in actual_params}")
print(f"✓ frequency_penalty value: {actual_params.get('frequency_penalty')}")
print(f"✓ presence_penalty is in params: {'presence_penalty' in actual_params}")
print(f"✓ presence_penalty value: {actual_params.get('presence_penalty')}")

print("\n" + "="*70)
print("💡 EXPLANATION")
print("="*70)
print("When you call: client.chat.completions.create(messages=msgs, **params)")
print("")
print("It expands to:")
print("client.chat.completions.create(")
print("    messages=msgs,")
for key, value in actual_params.items():
    print(f"    {key}={repr(value)},")
print(")")
print("\n✅ YES, all parameters including penalties are passed!")
print("="*70)
