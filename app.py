# importing the chat function and ChatResponse class from the ollama module
from ollama import chat
from ollama import ChatResponse

response: ChatResponse = chat(model='llama3.2', messages=[
  {
    'role': 'user',
    'content': 'what is the best openings in chess?',
  },
])
print(response['message']['content'])
# or access fields directly from the response object
print(response.message.content)