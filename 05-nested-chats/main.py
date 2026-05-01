import autogen
import dotenv
import os

env_file_path=dotenv.find_dotenv(".env")
dotenv.load_dotenv(env_file_path,override=True)

config_list=[{"model":os.getenv("OPENAI_MODEL_NAME"),
              "api_key":os.getenv("OPENAI_API_KEY"),
              "base_url":os.getenv("OPENAI_API_BASE")}]

print(config_list)

llm_config={'config_list':config_list}

writer=autogen.AssistantAgent(name="writer",
                       llm_config=llm_config,
                       system_message="""You are a professional writer,known for your insightful and engaging articles
                       you transform complex concepts in to compelling narratives. you should improve the quality of content based on the
                       input from the user""" 
                       )

user_proxy=autogen.UserProxyAgent(name="User",human_input_mode="NEVER",
                       is_termination_msg= lambda x:x.get("content","").find("TERMINATE")>=0,
                       code_execution_config={"last_n_messages":1,
                                              "work_dir":"my_code",
                                              "use_docker":False})

critic=autogen.AssistantAgent(name="critic",llm_config=llm_config,
                       system_message="""You are a critic, known for your thoroughness and committment to the standards.
                       your task is to scrutinize contents for any harmful elements or regulatory violations, ensuring all
                       materials align with required guidelines
                       """)


def reflection_message(recipient,sender):
    print("Reflecting ....")
    return f"""Reflect and provide critique on the following writing. 
            \n\n {recipient.chat_messages_for_summary(sender)[-1]['content']}"""

user_proxy.register_nested_chats([{"recipient":critic,
                                   "message":reflection_message,
                                   "summary_method":"last_msg",
                                   "max_turns":1}],trigger=writer)



user_proxy.initiate_chat(recipient=writer,message="Write a concise but engaging blogpost on meta",
                         max_turns=5,summary_method="last_msg")