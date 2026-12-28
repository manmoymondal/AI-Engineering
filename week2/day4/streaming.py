import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key=os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("API key kidhar hain bhai?")

client=Groq(api_key=my_api_key)
model = "openai/gpt-oss-120b"

prompt="tell me how internet works?"
message={
    "role":"user",
    "content":prompt
}
messages=[message]

#response=client.chat.completions.create(model=model,messages=messages)
#answer=response.choices[0].message.content
#print(answer)

stream=client.chat.completions.create(model=model,messages=messages,stream=True)
for chunk in stream:
    if not chunk.choices:          # guards against a chunk with no choices
        continue
    content=chunk.choices[0].delta.content
    if content:
        print(content,end="",flush=True)

print()    # newline, so your terminal prompt doesn't stick to the answer         
