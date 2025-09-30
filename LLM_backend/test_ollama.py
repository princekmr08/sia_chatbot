from langchain_community.llms import Ollama

# Connect to the model
llm = Ollama(model="mistral")

# Test prompt
prompt = "Say hello in a friendly way."

# Generate response
response = llm(prompt)
print("LLM Response:", response)
