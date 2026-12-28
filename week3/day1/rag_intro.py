import os 
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key=os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("API key kidhar hain bhai?")

client=Groq(api_key=my_api_key)
model = "openai/gpt-oss-120b"

#Step1 -- Make a knowledge base
Knowledge_base={
    "age" : " The age of pratyush is 25 years",
    "net worth" : "The net worth of pratyush is 2000"
}

#Step2 -- Retreiev the relevant info
def retrieve_info(question):
    question=question.lower()
    if "age" in question:
        return Knowledge_base["age"]
    elif "net worth" in question:
        return Knowledge_base["net worth"]
    else:
        return None

def ask_llm(question):
    #Step3 -- Give the context to  the llm now
    context=retrieve_info(question)

    system_prompt=f"""Give me answer in one line only.Give me anser based on this context only ,does'nt hallucinate. context:{context}"""
    system_message={
        "role":"system",
        "content":system_prompt
    }
    message={
        "role":"user",
        "content":question
    }
    messages=[system_message,message]
    response=client.chat.completions.create(model=model,messages=messages)
    answer=response.choices[0].message.content
    return answer

#question="how old is pratuysh ?"
#question="what is age?"     # I have not ask about but still  it give sme age of pratusyh
#quetsion="what is the aage of pratuysh?"  #will not answer just becuase of the spelling of aage which shuld be age
question="what is the age of pratuysh?"  #same question as before but difffernt answer due to rigitdity of the retrieveal sofwtare 
print(ask_llm(question))