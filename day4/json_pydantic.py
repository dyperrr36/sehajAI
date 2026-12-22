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
role="user"


# structure it using pydantic
from pydantic import BaseModel
class Ticket(BaseModel):
    name:str
    email:str
    issue:str

schema=Ticket.model_json_schema()

response_format={
    "type":"json_object"
}

system_prompt=f""""
Extract the personal information from the ticket strictly based on this schema and give me a json output.
{schema}
"""
message_system={
    "role":"system",
    "content":system_prompt
}
#########################

text="Hello my name is sehaj . i have an iphone which is not working . my address is delhi. my email is abc@gmail.com. my contact no. is 9843"
prompt=f""""
This is a customer ticket. please extract thr personal information from this .
{text}
"""
message = {
    "role": role,
    "content":prompt
}

messages = [message_system , message]

response = client.chat.completions.create(model=model, messages=messages, response_format=response_format)


answer=response.choices[0].message.content
print(answer)