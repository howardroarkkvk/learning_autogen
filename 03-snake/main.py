import autogen
import dotenv
import os

env_file_path=dotenv.find_dotenv(".env")
dotenv.load_dotenv(env_file_path,override=True)

config_list=[{"model":os.getenv("OPENAI_MODEL_NAME"),
              "api_key":os.getenv("OPENAI_API_KEY"),
              "base_url":os.getenv("OPENAI_API_BASE")}]

print(config_list)


llm_config={"cache_seed":42,
            "temperature":0,
            "config_list":config_list,
            "timeout":120}


user_proxy=autogen.UserProxyAgent(name="User",
                       system_message="Executor, Execute the code writtern by the coder and suggest updates if there are any",
                       human_input_mode="NEVER",
                       code_execution_config={"work_dir":"code",
                                              "use_docker":False,
                                              "last_n_messages":3}
                        )

coder=autogen.AssistantAgent(name="Coder",
                       llm_config=llm_config,
                       system_message="""If you want the user to save the code in a file before executing it , put # filename:<filename> as the first line inside the code block
                       Coder, your job is to write complete code, You primarily are a game programmer, Make sure to save the code to disk""")


pm=autogen.AssistantAgent(name="project_manager",
                       llm_config=llm_config,
                       system_message="""Help plan out to create games""")

group_chat=autogen.GroupChat([user_proxy,coder,pm],messages=[],max_round=10)

manager=autogen.GroupChatManager(groupchat=group_chat,llm_config=llm_config)

user_proxy.initiate_chat(manager,message="""I would like to create a snake game in python , make sure that the game ends when the player hits the side of the screen""")