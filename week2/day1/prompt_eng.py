import os 
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key=os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("API key kidhar hain bhai?")

client=Groq(api_key=my_api_key)
model = "openai/gpt-oss-120b"

def llm_ans(prompt):
    message={
        "role":"user",
        "content":prompt
        }
    messages=[message]
    response=client.chat.completions.create(model=model,messages=messages)
    ans=response.choices[0].message.content
    return ans

bad_prompt="""
This is a user complaint:
My laptop is not working
Classify this
"""

bad_prompt1="""
This is a user complaint:
give me example of python function
Classify this
"""

good_prompt="""
#role
You are a support assistant in a laptop/mobile company
#Task
You have to classify the issue in a category
#Constraint
You have to classify the issue in one of these three catgories: billing,technical,refund
#OUTPUT FORMAT
Your answer should be in one word only. The one word shoud be one of the categories given in constraints
#Example
For instance if a user compalin says he wants a refund then the category is Return
#FALLBACK
If the issue is unrelated to any of the categories mentioned in constraints, then the answer should be OTHER

This is a user complaint:
my laptop is not working 

"""

print(llm_ans(good_prompt))