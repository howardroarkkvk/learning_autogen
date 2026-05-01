from openai import OpenAI
from dotenv import load_dotenv
import os

# model="gemini-2.5-flash"
# apikey="AIzaSyDVvBD9MwADomFmrN_KumKCJLxHJ7btlJQ"
load_dotenv(override=True)

openai_access_client=OpenAI(base_url="https://models.github.ai/inference",#https://models.inference.ai.azure.com",
       api_key=os.getenv("GITHUB_OPEN_AI"))

response=openai_access_client.chat.completions.create(model='GPT-4o',
                                             messages=[{"role":"user",
                                                       "content":"Explain transformers simply"}])


print(response.choices[0].message.content)
