import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from time import sleep

load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API KEY NOT FOUND")

client=Groq(api_key=my_api_key)
model = "openai/gpt-oss-120b"

JD="""
We are hiring a Backend Python Developer.

Requirements:
- Strong Python
- FastAPI or Django
- PostgreSQL
- Docker
- AWS
- REST APIs
- 2+ years of experience
"""
RESUME="""
Name: Rahul Sharma

Experience:
3 years as a Software Developer.

Skills:
Python, FastAPI, MySQL, Docker,
REST APIs, Git

Projects:
Built a food delivery backend using
FastAPI and MySQL.

Deployed applications using Docker.
"""

def ask_llm(system_prompt , user_prompt):
    sys_msg={
        "role":"system",
        "content":system_prompt
    }
    user_msg={
        "role":"user",
        "content":user_prompt
    }
    messages=[sys_msg, user_msg]
    response=client.chat.completions.create(model=model, messages=messages)
    answer=response.choices[0].message.content
    return answer

def step1_res_extract(RESUME):
    system_prompt="""
    you are a profrssional HR assistant. Extract the skills form the candidates
    resume provided. Only return the skills no other information. Do not invent any 
    skills by yourself.
        output format:
    skills should be seperated by comms . just retrun comms seperated skills 
    do not return any other filler informaton
    """

    user_prompt=f"""
    Extarct the skills from the resume
    {RESUME}
    """

    return ask_llm(system_prompt, user_prompt)

def step2_JD_extract(JD):
    system_prompt="""
    you are a profrssional HR assistant. Extract the skills form the candidates
    resume provided. Only return the skills no other information. Do not invent any 
    skills by yourself.
    output format:
    skills should be seperated by comms . just retrun comms seperated skills 
    do not return any other filler informaton
    """

    user_prompt=f"""
    Extarct the skills from this JD
    {JD}
    """

    return ask_llm(system_prompt, user_prompt)

def step3_match(candidate,jd):
    system_prompt="""
    you are a proffessional HR assistant. compare the skills of the candidate and the skills 
    required in the JD and produce a final score between 1 and 100. also produce a short verdic 
    whether the candidate is a good fit for the role.
    """
    user_prompt=f"""
    Comapre and match the skills
    JD:
    {jd}
    candidate:
    {candidate}
    """
    return ask_llm(system_prompt, user_prompt)

candidate=step1_res_extract(RESUME)
sleep(2)
jd=step2_JD_extract(JD)
sleep(2)
score=step3_match(candidate , jd)
print(score)