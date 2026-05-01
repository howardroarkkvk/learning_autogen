import autogen
from dotenv import load_dotenv
import os
from pathlib import Path
def main():

    load_dotenv(override=True)
    path=r"D:\learning_autogen"
    GITHUB_MOD_NAME=os.getenv("OPENAI_MODEL_NAME")
    API_KEY=os.getenv("OPENAI_API_KEY")

    for file in Path(path).glob("**/*"):
        my_path=Path(file)
        if ".env" in my_path.name:
            env_file_path=Path(file)
 
    print(str(env_file_path))

    # config_list=autogen.config_list_from_dotenv(dotenv_file_path=str(env_file_path),model_api_key_map={os.getenv("OPENAI_MODEL_NAME"):"OPENAI_API_KEY"})
    # print([config_list[0]])
    # updated_config_list=[config_list[0]]

    config_list = [
                    {
                        "model": os.getenv("OPENAI_MODEL_NAME"),
                        "api_key": os.getenv("OPENAI_API_KEY"),
                        "base_url": os.getenv("GITHUB_URL")
                    }
        ]

    assistant=autogen.AssistantAgent(name="Assistant",
                           llm_config={"config_list":config_list})
    
    user_proxy=autogen.UserProxyAgent(name="User",
                                      human_input_mode="TERMINATE",#NEVER,ALWAYS
                                      code_execution_config={"work_dir":"coding","use_docker":False,"timeout":60})

    user_proxy.initiate_chat(recipient=assistant,message="plot a chart of META and TESLA stock price change")


if __name__=="__main__":
    main()