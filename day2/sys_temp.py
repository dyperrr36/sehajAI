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
prompt="suggest me a food"
message_system={
    "role": "system",
    "content": "you are a most creataive cheif there"
}
message = {
    "role": role,
    "content":prompt
}

messages = [message_system , message]
#temperature is default 0

response = client.chat.completions.create(model=model, messages=messages, temperature =2)
#print(response)


answer=response.choices[0].message.content
print(answer)