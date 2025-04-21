from litellm import completion

# azure call
response = completion(
    model = "azure/gpt-4o-standard", 
    messages = [{ "content": "Hello, how are you?","role": "user"}]
)
print(response)