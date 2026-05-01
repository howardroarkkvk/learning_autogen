import dotenv
import os
import autogen
from typing import Literal
from typing_extensions import Annotated


env_file_path=dotenv.find_dotenv(".env")
dotenv.load_dotenv(env_file_path,override=True)

config_list=[{"model":os.getenv("OPENAI_MODEL_NAME")
              ,"api_key":os.getenv("OPENAI_API_KEY")
            ,"base_url": str(os.getenv("OPENAI_API_BASE")) #   ,"base_url":os.getenv("OPENAI_API_BASE")
              }]

print(config_list)

llm_config={"config_list":config_list,
            "timeout":120,
            }

currency_bot=autogen.AssistantAgent(name="currency_bot",
                       system_message="For currency exchange tasks, only use the functions you have been provided with." \
                       "Reply TERMINATE when the task is done.",
                       llm_config=llm_config)
user_proxy=autogen.UserProxyAgent(name="user_proxy",
                       human_input_mode="NEVER",
                       max_consecutive_auto_reply=5,
                       code_execution_config=False,
                       is_termination_msg=lambda x:x.get("content","") and x.get("content","").rstrip().endswith("TERMINATE"))

# Literal is used for restricted set of exact allowed values... when currency_symbol is used it looks for both these values
# if any other value is mentioned it throws error

CurrencySymbol=Literal["USD","EUR"]

def exchange_rate(base_currency:CurrencySymbol,quote_currency:CurrencySymbol):
    if base_currency==quote_currency:
        return 1.0
    elif base_currency=="USD" and quote_currency=='EUR':
        return 1/1.09
    elif base_currency=="EUR" and quote_currency=="USD":
        return 1/1.1
    else:
        raise ValueError(f"unknow currencies {base_currency}, {quote_currency}")


@user_proxy.register_for_execution()
@currency_bot.register_for_llm(description="currency exchange calculator")
def currency_calculator(base_amount:Annotated[float,"Amount of currency in Base currency"],
                        base_currency:Annotated[CurrencySymbol,"Base currency"]="USD",
                        quote_currency:Annotated[CurrencySymbol,"Quote currency"]="EUR"):
    quote_amount=exchange_rate(base_currency,quote_currency)*base_amount
    return f"{quote_amount} - {quote_currency}"
    
user_proxy.initiate_chat(currency_bot,message="what is the equivalent amount of 1000 USD in EUR?")






