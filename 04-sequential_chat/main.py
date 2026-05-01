import autogen
import dotenv
import os

env_file_path=dotenv.find_dotenv(".env")
dotenv.load_dotenv(env_file_path,override=True)

config_list=[{"model":os.getenv("OPENAI_MODEL_NAME"),
              "api_key":os.getenv("OPENAI_API_KEY"),
              "base_url":os.getenv("OPENAI_API_BASE")}]

print(config_list)

llm_config={"temperature":0,
            "config_list":config_list,
            "timeout":120
            }


assistant_quote1=autogen.AssistantAgent(name="assistant1",
                       system_message="""You are an assistant who give quotes, return 'TERMINATE' when task is done """,
                       llm_config=llm_config)

assistant_quote2=autogen.AssistantAgent(name="assistant2",
                       system_message="""You are an assistant who give quotes, return 'TERMINATE' when task is done """,
                       llm_config=llm_config,
                       max_consecutive_auto_reply=1)

assistant_create_new=autogen.AssistantAgent(name="assistant3",
                       system_message="""You will create Quotes based on others, return 'TERMINATE' when task is done """,
                       llm_config=llm_config,
                       max_consecutive_auto_reply=1)

user_proxy=autogen.UserProxyAgent(name="user_proxy",human_input_mode="NEVER",code_execution_config=False,max_consecutive_auto_reply=10,
                       is_termination_msg= lambda msg: msg.get("content") is not None and "TERMINATE" in msg['content']) # this is like when to terminate the conversation


user_proxy.initiate_chats([{"recipient":assistant_quote1,
                            "message": "give a quote from a famous author",
                            "clear_history":True,
                            "silent":False,
                            "summary_method":"last_msg"},
                            {"recipient":assistant_quote2,
                             "message":"give another quote from a famous author",
                            "clear_history":True,
                            "silent":False,
                            "summary_method":"last_msg"},
                            {"recipient":assistant_create_new,
                             "message":"based on the previous quotes come up with your own",
                            "clear_history":False,
                            "silent":False,
                            "summary_method":"last_msg"}]) #"reflection_with_llm" this is useful in mutli step chats...
