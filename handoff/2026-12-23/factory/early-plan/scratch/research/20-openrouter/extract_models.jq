.data[] | 
select((.name | test("code|llama|mistral|qwen|deepseek|gpt|claude|sonnet|haiku|reasoning"; "i")) or
       (.description | test("code|agent|tool|function"; "i"))) |
{
  model: .canonical_slug,
  name: .name,
  pricing_prompt: (.pricing.prompt | tonumber),
  pricing_complete: (.pricing.completion | tonumber),
  context: .context_length,
  arch: .architecture.modality,
  supports_tools: (.supported_parameters | index("tools") != null)
}
