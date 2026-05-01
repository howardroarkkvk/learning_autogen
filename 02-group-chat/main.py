import autogen
import dotenv
import os


# creation of config list
path=dotenv.find_dotenv(".env")
dotenv.load_dotenv(override=True,dotenv_path=path)
config_list=autogen.config_list_from_dotenv(path,model_api_key_map={"openai/gpt-4o":os.getenv("OPENAI_API_KEY")})#,filter_dict={"model":["gpt-4o"]}
print(config_list)
new_config_list=[]
for config in config_list:
    if config['model']=='gpt-4o':
        new_config_list.append(config)
    elif config==config_list[-1] and config['model']!='gpt-4o':
        config["base_url"]=os.getenv("OPENAI_API_BASE")
        config["model"]="gpt-4o"
        new_config_list.append(config)
print(new_config_list)

llm_config={
    "cache_seed":41,
    "temperature":0,
    "config_list":new_config_list,
    "timeout":120 # in seconds
}

# user proxy agent is basically a user or tool or anything which is not llm....
user_proxy=autogen.UserProxyAgent(name="Admin",
                       system_message="""A human Admin. Interact with the planner to discuss the plan. Plan execution needs to be approved by this admin""",
                       code_execution_config={"work_dir":"code",
                                            "use_docker":False},
                       human_input_mode="TERMINATE")


planner=autogen.AssistantAgent(name="Planner",
                               system_message=""""Planner. Suggest a plan. Revise the plan based on feedback from admin and critic, until admin approval.
                                The plan may involve an engineer who can write code and a scientist who doesn't write code.
                                Explain the plan first. Be clear which step is performed by an engineer, and which step is performed by a scientist.""",
                                llm_config=llm_config
                                       )
critic=autogen.AssistantAgent(name="critic",system_message="""Critic. Double check plan, claims, code from other agents and provide feedback. Check whether the 
                                    plan includes adding verifiable info such as source URL.""",llm_config=llm_config)

engineer=autogen.AssistantAgent(name="Engineer",
                       system_message="""Engineer. You follow an approved plan. Make sure you save code to disk.  You write python/shell 
                    code to solve tasks. Wrap the code in a code block that specifies the script type and the name of the file to 
                        save to disk.""",
                       llm_config=llm_config)

scientist=autogen.AssistantAgent(name="Scientist",
                                 llm_config=llm_config,
                                 system_message="""Scientist. You follow an approved plan. You are able to categorize papers after seeing their 
    abstracts printed. You don't write code.""")


group_chat=autogen.GroupChat(agents=[user_proxy,engineer,scientist,planner,critic],max_round=12)


manager=autogen.GroupChatManager(groupchat=group_chat,llm_config=llm_config)

user_proxy.initiate_chat(manager,message="""Find papers on LLM applications from arxiv in the last week, create a markdown table of different domains.""")

