import autogen
import dotenv
import os
from pathlib import Path
def main():

    path=dotenv.find_dotenv(".env")
    dotenv.load_dotenv(override=True,dotenv_path=path)

    config_list=autogen.config_list_from_dotenv(path)

    config_list[-1]["base_url"]=os.getenv("OPENAI_API_BASE")
    config_list[-1]["model"]="gpt-4o"
    new_config_list=[config_list[-1]]
    print(new_config_list)

    # this is the agent with llm which has intelligence to decide on what action to take....
    assistant=autogen.AssistantAgent(name="Assistant",
                           llm_config={"config_list":new_config_list})
    
    # user proxy agent is to perform tool calling, actions, etc
    user_proxy=autogen.UserProxyAgent(name="User",
                                      human_input_mode="TERMINATE",#NEVER,ALWAYS
                                      code_execution_config={"work_dir":"coding","use_docker":False,"timeout":60})

    user_proxy.initiate_chat(recipient=assistant,message="plot a chart of META and TESLA stock price change")


if __name__=="__main__":
    main()