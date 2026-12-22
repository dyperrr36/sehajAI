
import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API KEY NOT FOUND")

client = Groq(api_key=my_api_key)

model = "openai/gpt-oss-120b"
role = "user"

# 3 prompts
prompt1 = "hi!"
prompt2 = "explain time travel in detail in 100 words"
prompt3 = "Write a 1000 word essay on machine learning"

prompts = [prompt1, prompt2, prompt3]

for prompt in prompts:
    message = {
        "role": role,
        "content": prompt
    }

    messages = [message]

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        max_tokens=500
    )

    usage = response.usage

    print(
        f"Prompt: {prompt} --> "
        f"Your tokens: {usage.prompt_tokens} "
        f"Completion tokens: {usage.completion_tokens}"
        f"Finish reason: {response.choices[0].finish_reason}"
    )

# prompt="suggest me a food"
# message_system={
#     "role": "system",
#     "content": "you are a most creataive cheif there"
# }
# message = {
#     "role": role,
#     "content":prompt
# }

# messages = [message_system , message]
# #temperature is default 0

# response = client.chat.completions.create(model=model, messages=messages, temperature =2)
# #print(response)

# print("#################################")

# answer=response.choices[0].message.content
# print(answer)