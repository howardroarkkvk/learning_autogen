import autogen


def main():

    config_list=[{"model":"phi-2",
                "api_key":"lm-studio",
                "base_url":"http://localhost:1234/v1" 
                }]

    phi2={"config_list":config_list,
        "cache_seed":None,
        "max_tokens":1024}
    
    phil=autogen.ConversableAgent(name="Phil",
                             llm_config=phi2,
                             system_message="Your name is phil and you are a comedian")
    

    user_proxy=autogen.UserProxyAgent(name="user_proxy",
                           code_execution_config=False,
                           default_auto_reply="...",
                           human_input_mode="NEVER")
    
    user_proxy.initiate_chat(phil, message="Tell me a joke")


if __name__=="__main__":
    main()