import sqlite3
import autogen
import pandas as pd
import dotenv
import os
import json

env_file_path=dotenv.find_dotenv(".env")
dotenv.load_dotenv(env_file_path,override=True)

config_list=[{"model":os.getenv("OPENAI_MODEL_NAME")
              ,"api_key":os.getenv("OPENAI_API_KEY")
            ,"base_url": str(os.getenv("OPENAI_API_BASE")) #   ,"base_url":os.getenv("OPENAI_API_BASE")
              }]

print(config_list)

llm_config={"config_list":config_list,
            "temperature":0}

class SafeJSONEncoder(json.JSONEncoder):
    def default(self,obj):
        try:
            return super().default(obj)
        except TypeError:
            return str(obj)
json._default_encoder=SafeJSONEncoder()
            
  



logging_session_id=autogen.runtime_logging.start(config={"dbname":"logs.db"})
print("started logging session id "+str(logging_session_id))

assistant=autogen.AssistantAgent(name="assistant",llm_config=llm_config)

user_proxy=autogen.UserProxyAgent(name="user_proxy",code_execution_config=False,human_input_mode="NEVER",
                       is_termination_msg=lambda x: "TERMINATE" in x['content'])

user_proxy.initiate_chat(assistant,message="What is the height of sears towers? only respond with answer and terminate")

autogen.runtime_logging.stop()





