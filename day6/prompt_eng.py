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


def llm_ans(prompt):
    message={
        "role": "user",
        "content": prompt
    }
    message=[message]
    response=client.chat.completions.create(model=model, messages=message)
    ans=response.choices[0].message.content
    return ans

bad_prompt=""""
#role:
###########################################################
you are a support assistant at a mobile/laptop company

#Task
you have to classiyf the issue in a category

#CONSTRAINS
you have to classfiy tghe isuue in one of the 3 category narly billing , technical, rerturn

#OUTPUT FORMAT
your answer should be in one word only . the one word should be one of the categories given in contraints

#EXAMPLE
for instance if a  user complain says he wants a refund thrn the category is refund

#FALLBACK
if the issue is unrealted to any of the category mentioned in constraints then anser is OTHER
##########################################################
This is a user complaint:
my girl friend is pregent
"""



print(llm_ans(bad_prompt))

####### promt eng