import autogen
from typing import Annotated
import datetime
from zoneinfo import ZoneInfo
import dotenv
import os


env_file_path=dotenv.find_dotenv(".env")
dotenv.load_dotenv(env_file_path,override=True)

config_list=[{"model":os.getenv("OPENAI_MODEL_NAME")
              ,"api_key":os.getenv("OPENAI_API_KEY")
            ,"base_url": str(os.getenv("OPENAI_API_BASE")) #   ,"base_url":os.getenv("OPENAI_API_BASE")
              }]

print(config_list)

llm_config={"config_list":config_list,
            }
def get_weather(location:Annotated[str,"The location"]):
    if location=="Florida":
        return "It's hot in Florida"
    elif location =="Maine":
        return "It's cold in Maine"
    else:
        return f"i don't know this place {location}"
    
def get_time(timezone:Annotated[str,"the time zone we are in"]):
    updated_tz=ZoneInfo(timezone)
    now=datetime.datetime.now(updated_tz)

    return f"current time in your {updated_tz} is {now}"

assistant=autogen.ConversableAgent(name="Assistant",
                         system_message="you are a helpful AI assistant return TERMINATE when task is done",
                         llm_config=llm_config)

user_proxy=autogen.ConversableAgent(name="user",
                         human_input_mode="NEVER",
                         is_termination_msg=lambda msg:msg.get("content") is not None and "TERMINATE" in msg.get("content"))

assistant.register_for_llm(name="get_weather",description="Get the current weather for specific location")(get_weather)
assistant.register_for_llm(name="get_time",description="The IANA time zone name, e.g. America/Los_Angeles")(get_time)

user_proxy.register_for_execution(name="get_weather")(get_weather)
user_proxy.register_for_execution(name="get_time")(get_time)
# print(get_time("Asia/Kolkata"))

user_proxy.initiate_chat(assistant,message="What is the time in Florida and how is it's weather?")


