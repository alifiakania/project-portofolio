# -*- coding: utf-8 -*-
"Weather"

import os
import json
import time
from tqdm import tqdm
from google import genai
from google.genai import types
from google.colab import userdata

api_key_wet=userdata.get('WEATHER')
api_key=userdata.get('GEMINI_API')
client = genai.Client(api_key=api_key)

weather_function = {
    "name": "get_weather",
    "description": "Get the current weather for a city",
    "parameters": {
        "type": "object",
        "properties": {
            "city": {
                "type": "string",
                "description": "The name of the city"
            }
        },
        "required": ["city"]
    }
}

tools = types.Tool(
    function_declarations=[weather_function]
)
config = types.GenerateContentConfig(
    tools=[tools]
)
import requests
def get_weather(city: str):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key_wet}&units=metric"

    response = requests.get(url)
    data = response.json()

    return{
        "city": data["name"],
        "temperature": data["main"]["temp"],
        "condition": data["weather"][0]["main"],
    }
response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents="What is the weather in London?",
    config=config
)
fc = response.candidates[0].content.parts[0].function_call

def handle_tool_call(name, arguments):
    if name == "get_weather":
        return get_weather(arguments["city"])

result = handle_tool_call(fc.name, fc.args)

tool_response = types.Part.from_function_response(
    name=fc.name,
    response=result
)
types.Content(
    role="user",
    parts=[tool_response]
)
contents = [
    types.Content(
        role="user",
        parts=[
            types.Part.from_text(
                text="What is the weather in London?"
            )
        ]
    ),
    response.candidates[0].content,
    types.Content(
        role="user",
        parts=[tool_response]
    )
]
final_response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents=contents,
    config=config
)
print(final_response.text)