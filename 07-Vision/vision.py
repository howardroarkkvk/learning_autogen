import autogen
from autogen.agentchat.contrib.multimodal_conversable_agent import MultimodalConversableAgent
import dotenv
import os 


env_file_path=dotenv.find_dotenv(".env")
dotenv.load_dotenv(env_file_path,override=True)

config_list=[{"model":os.getenv("OPENAI_MODEL_NAME")
              ,"api_key":os.getenv("OPENAI_API_KEY")
            ,"base_url": str(os.getenv("OPENAI_API_BASE")) #   ,"base_url":os.getenv("OPENAI_API_BASE")
              }]

print(config_list)


image_goldendoodle = "https://th.bing.com/th/id/R.422068ce8af4e15b0634fe2540adea7a?rik=y4OcXBE%2fqutDOw&pid=ImgRaw&r=0"
image_corgi = "https://cdn.pixabay.com/photo/2019/08/19/07/45/corgi-4415649_1280.jpg"
image_luigi_yoshi_mario = "https://cdn.pixabay.com/photo/2016/07/30/14/25/mario-1557240_1280.jpg"
image_super_nintendo = "https://cdn.pixabay.com/photo/2018/04/26/06/59/technology-3351286_1280.jpg"
image_mitochondria = "https://cdn.pixabay.com/photo/2021/07/18/05/36/cell-6474673_1280.jpg"
image_waldo = "https://i.stack.imgur.com/reNlF.jpg"

image_agent=MultimodalConversableAgent(name="image-explainer",llm_config={"config_list":config_list,
                                                              "temperature":0.5,
                                                              "max_tokens":500})

user_proxy=autogen.UserProxyAgent(name="user_proxy",
                       system_message="A human Admin",
                       human_input_mode="NEVER",
                       max_consecutive_auto_reply=0,
                       code_execution_config=False)


user_proxy.initiate_chat(image_agent,message=f"""can you describe this image in detail <img {image_goldendoodle}>""")

user_proxy.send(
    message=f"""
        What dog is this a picture of? <img {image_corgi}>

        Which of these dogs tends to bark more, this one or the previous dog image?
    """,
    recipient=image_agent
)

