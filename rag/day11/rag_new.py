import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API KEY NOT FOUND")

client=Groq(api_key=my_api_key)
model = "openai/gpt-oss-120b"

#step 1
knowledge_base={
    "age":"the age of pratyush is 25 years",
    "net worth":"net worth is 20000"
}

#step 2
def retrieve_info(question):
    question=question.lower()
    if"age" in question:
        return knowledge_base["age"]
    elif"net worth" in question:
        return knowledge_base["net worth"]
    else:
        return None

def ask_llm(question):
    context=retrieve_info(question)

    sys_prompt=f"""answer in one line only. answer only based on this context. do not hullucinate. context: {context}"""
    system_message={
        "role":"system",
        "content": sys_prompt
    }
    message={
        "role":"user",
        "content": question
    }
    messages=[system_message,message]
    response=client.chat.completions.create(model=model, messages=messages)
    answer=response.choices[0].message.content
    return answer

question="what is pratyush's net worth"
print(ask_llm(question)) 