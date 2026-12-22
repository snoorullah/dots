#!/bin/bash
# Phase 2: 1-Task Exploratory Gate
# Tests: docstring generation on 5 models (Tinsel, GLM 5.2, DeepSeek v3.2, Qwen3, Sonnet)
# Expected spend: $0.50
# Env: set OPENROUTER_KEY before running

set -e

BUDGET_LIMIT=0.50
SPEND=0

test_model() {
  local model=$1
  local provider_order=$2
  local max_tokens=$3
  local name=$4

  echo "=== Testing $name ==="

  # Hardcoded docstring task (50-line Python function)
  read -r -d '' TASK << 'PYTHON' || true
def calculate_fibonacci(n: int) -> list:
    """
    Args:
        n: Position in Fibonacci sequence (0-indexed)
    Returns:
        List of Fibonacci numbers up to position n
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    
    result = []
    a, b = 0, 1
    
    for i in range(n + 1):
        if i == 0:
            result.append(a)
        elif i == 1:
            result.append(b)
        else:
            c = a + b
            result.append(c)
            a = b
            b = c
    
    return result

# More context lines to reach ~50 lines total
PYTHON

  # Test request with deterministic routing
  local response=$(curl -s -X POST https://openrouter.ai/api/v1/chat/completions \
    -H "Authorization: Bearer $OPENROUTER_KEY" \
    -H "Content-Type: application/json" \
    -d @- << JSON
{
  "model": "$model",
  "messages": [
    {
      "role": "user",
      "content": "Write a Google-style docstring for this Python function:\n\n$TASK"
    }
  ],
  "temperature": 0,
  "max_tokens": $max_tokens,
  "seed": 1,
  "provider": {
    "order": $provider_order,
    "allow_fallbacks": false,
    "require_parameters": true,
    "max_price": {
      "prompt": 1,
      "completion": 4
    }
  },
  "reasoning": {
    "enabled": false
  }
}
JSON
  )

  # Parse response
  local cost=$(echo "$response" | jq -r '.usage.cost // 0' 2>/dev/null || echo "0")
  local tokens_in=$(echo "$response" | jq -r '.usage.prompt_tokens // 0' 2>/dev/null || echo "0")
  local tokens_out=$(echo "$response" | jq -r '.usage.completion_tokens // 0' 2>/dev/null || echo "0")
  local provider=$(echo "$response" | jq -r '.provider // "unknown"' 2>/dev/null || echo "unknown")
  local message=$(echo "$response" | jq -r '.choices[0].message.content // ""' 2>/dev/null || echo "")

  # Check pass
  local pass=0
  if echo "$message" | grep -q "Args:" && echo "$message" | grep -q "Returns:"; then
    pass=1
  fi

  echo "  Cost: \$$cost | Tokens: in=$tokens_in out=$tokens_out | Provider: $provider | Pass: $pass"
  echo "  Output (first 200 chars): ${message:0:200}..."

  # Update total
  SPEND=$(echo "$SPEND + $cost" | bc)
  
  if (( $(echo "$SPEND > $BUDGET_LIMIT" | bc -l) )); then
    echo "⚠ Budget exceeded ($SPEND > $BUDGET_LIMIT). Stopping tests."
    exit 1
  fi
}

# Run tests
echo "Phase 2: Docstring Task Exploration"
echo "Budget: $BUDGET_LIMIT, Spend so far: $SPEND"
echo ""

# Candidates: 1 per tier + ref
# Note: free models tested separately; they don't cost
# test_model "stealth/tinsel-alpha" '["~stealth/tinsel-alpha"]' 1024 "Tinsel Alpha (free)"

test_model "z-ai/glm-5.2" '["DeepInfra"]' 512 "GLM 5.2 (Tier 1)"
test_model "deepseek/deepseek-v3.2" '["Baidu"]' 1024 "DeepSeek v3.2 (Tier 2)"
test_model "qwen/qwen3-coder-next" '["Parasail"]' 1024 "Qwen3-coder-next (Tier 2)"
test_model "anthropic/claude-sonnet-4.5" '["Anthropic"]' 1024 "Sonnet 4.5 (Reference)"

echo ""
echo "Phase 2 Summary"
echo "Total spend: \$$SPEND / \$$BUDGET_LIMIT"
