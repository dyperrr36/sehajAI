import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
import re
from time import sleep

load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API KEY NOT FOUND")

client=Groq(api_key=my_api_key)
model = "openai/gpt-oss-120b"

#tools
def get_product_price(product):
    if product == 'iPhone 17':
        return 5000
    elif product == "iPhone 15":
        return 1000
    else:
        return 0

def calculator(expression):
    try:
        return eval(expression)
    except:
        return "calc error!"

tools = {
    "get_product_price": get_product_price,
    "calculator":calculator
}

system_prompt = """
You are a shopping assistant.

You have these Tools:
get_product_prices(product)
calculator(expression)

IMPORTANT:
call tools exactly like these examples:

Action: get_product_prices("iPhone 17")
Action: calculator("5000 - 1000")

Never write:
get_product_price(product="iPhone 17")

Never write:
calculator(expression="5000 - 1000")

Follow rules:

1. Decide what you need to do next.
2. call only one tool at a time.
3. After writing an action  stop  immediatey.
4. Never guess or invent a tool result.
5. wait untill you recive an observatation.
6. then decide your next action.
7. When the task is complete ,  give the Final Answer.

Format:

thought: what you need to do
Action: tool_name(argument)

when finished:

final answer: your answer
"""

def run_agent(question):
    message=[
    {
        "role":"system",
        "content": system_prompt
    },
    {
        "role":"user",
        "content": question
    }
    ]

    for step in range(5):

        print("\n----------------")
        print("STEP", step+1)
        print("------------------")

        response=client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=message,
            temperature=0
        )    

        answer = response.choices[0].message.content

        print(answer)
        # agent has finished
        if "Final Aswer:" in answer:
            break

        #find the action
        match = re.search(
            r"Action:\s*(\w+)\((.*?)\)",
            answer
        )

        if match:
            tool_name = match.group(1)
            tool_input = match.group(2)
            tool_input = tool_input.strip()
            tool_input = tool_input.strip('"')

            #run the tool
            if tool_name in tools:

                tool = tools[tool_name]

                observation = tool(tool_input)

            else:
                observation = "tool not found"


            print(
                "Observation:",
                observation
            )

            # Add llm response to memory
            message.append({
                "role":"assistant",
                "content": answer
            })

            # Give tool result back to LLM
            message.append({
                "role":"user",
                "content": 
                "Observations: "
                + str(observation)
            })
            sleep(5)


prompt="""
I have 5000 rupees . what is the price of an iphone 17?
and how much money will i have left?
"""    

run_agent(prompt)