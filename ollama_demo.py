import ollama

client = ollama.Client()

model = "llama3.2"
prompt =  "Write a python code to calculate the factorial of a number"

response = client.generate(model=model, prompt=prompt)

print("Response from model")
print(response.response)

