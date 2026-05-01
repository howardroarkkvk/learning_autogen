import autogen
from typing import Annotated
from zoneinfo import ZoneInfo
import dotenv
import os
from huggingface_hub import InferenceClient
import random

env_file_path=dotenv.find_dotenv(".env")
dotenv.load_dotenv(env_file_path,override=True)

config_list=[{"model":os.getenv("OPENAI_MODEL_NAME")
              ,"api_key":os.getenv("OPENAI_API_KEY")
            ,"base_url": str(os.getenv("OPENAI_API_BASE")) #   ,"base_url":os.getenv("OPENAI_API_BASE")
              }]

print(config_list)

def create_image(message:Annotated[str,"the response from LLM"]):
    client = InferenceClient(   provider="nscale",   api_key=os.getenv("HF_API_KEY"))

    # output is a PIL.Image object
    image = client.text_to_image(message, model="stabilityai/stable-diffusion-xl-base-1.0",)
    random_number=random.randint(1,1000000)
    file_name="image"+str(random_number)+".png"
    image.save(file_name)
    return message


llm_config={"config_list":config_list,
            "temperature":0.5,
            "seed":41}

assistant=autogen.AssistantAgent(name="assistant",
                       system_message="You are an helpful AI agent, return TERMINATE when the task is done",
                       llm_config=llm_config)

user=autogen.UserProxyAgent(name="user_proxy",
                       is_termination_msg=lambda msg: msg.get("content") is not None and "TERMINATE" in msg["content"],
                       human_input_mode="NEVER",
                       code_execution_config={"use_docker":False})

user.register_for_execution(name="create_image",description="create an image from text description")(create_image)
assistant.register_for_llm(name="create_image")(create_image)

user.initiate_chat(assistant,message="Create an image of professional futbal player")