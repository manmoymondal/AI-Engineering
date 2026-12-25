import os 
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key=os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("API key kidhar hey bhai")

client = Groq(api_key=my_api_key)
model= "openai/gpt-oss-120b"

role="user"
prompt1="Hi"
prompt2="tell me about india in 100 words"
prompt3="Tell me about asia in 10000 words"
prompts=[prompt1,prompt2,prompt3]
for prompt in prompts:
    message={
        "role":role,
        "content":prompt
    }
    messages = [message]
    response =  client.chat.completions.create(model=model,messages=messages,max_tokens=100)
    usage = response.usage
    print(f"prompt:{prompt} --> input_tokens:{usage.prompt_tokens} || output_tokens:{usage.completion_tokens} || toatl_tokens:{usage.total_tokens} || Finish reason:{response.choices[0].finish_reason} || answer:{response.choices[0].message.content}")
