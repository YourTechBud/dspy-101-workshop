client<llm> Phi4_14B {
  provider openai-generic
  options {
    model "microsoft/phi-4"
    api_key env.OPENROUTER_KEY
    base_url https://openrouter.ai/api/v1
  }
}

client<llm> Gemma3_12B {
  provider openai-generic
  options {
    model "google/gemma-3-12b-it"
    api_key env.OPENROUTER_KEY
    base_url https://openrouter.ai/api/v1
  }
}