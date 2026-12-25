import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("API key kaha hain bhai")

client = Groq(api_key=my_api_key)
model= "openai/gpt-oss-120b"

role = "user"
prompt= "I love you baby" 
message_System = {
    "role":"system",
    "content": "You are my loving girlfiend"
}
message ={
    "role": role,
    "content": prompt
}
messages = [message_System,message]

response = client.chat.completions.create(model=model,messages=messages,temperature=2)
print(response)

print("##############################")

answer=response.choices[0].message.content
print(answer)