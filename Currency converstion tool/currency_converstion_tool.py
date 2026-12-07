from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from langchain_core.tools import InjectedToolArg
from langchain_core.messages import HumanMessage, SystemMessage
from typing import Annotated
import requests
from dotenv import load_dotenv
import json

load_dotenv()

EXCHANGE_RATE_API_KEY = "API_key"

@tool
def get_conversion_rate(base_currency:str, target_curency:str) -> int:
    """ It will give us the current currency conversion rate between given base currency and target currency"""
    url = f"https://v6.exchangerate-api.com/v6/{EXCHANGE_RATE_API_KEY}pair/{base_currency}/{target_curency}"  
    response = requests.request(url=url, method="GET")
    result = response.json()
    return float(result["conversion_rate"])

@tool
def convert_base_currency_value(base_currency_value:int,conversion_rate: Annotated[float, InjectedToolArg]) -> float:
    """It will convert the base currency value to target currency based on the given conversion rate"""
    return base_currency_value * conversion_rate

### Manually call tools for testing
# usd_to_inr_rate = get_conversion_rate.invoke({"base_currency":"USD","target_curency":"INR"})
# print(convert_base_currency_value.invoke({"base_currency_value":10,"conversion_rate":usd_to_inr_rate}))


### tool binding with LLM
llm = ChatOpenAI(model="gpt-5.2")
llm_with_tools = llm.bind_tools([get_conversion_rate, convert_base_currency_value])

### Tool calling 

llm_conversation = [SystemMessage(
        content="""
        When the user asks for an exchange rate and currency
        conversion, generate both tool calls in the same response.

        Always call get_conversion_rate first and
        convert_base_currency_value second.

        Do not wait for the exchange rate result.
        The application will inject the conversion rate
        into the second tool during execution.
        """
    )]

query = HumanMessage("What is the conversion rate between USD to INR "
                "and based on that convert 10 USD to INR?"
    )

llm_conversation.append(query)

llm_response = llm_with_tools.invoke(llm_conversation)
llm_conversation.append(llm_response)

# print(llm_response.tool_calls)
## Tool execution
for tool_call in llm_response.tool_calls:
    #1: first tool call for get coversation rate
    if tool_call["name"] == "get_conversion_rate":
        tool_messages_1 = get_conversion_rate.invoke(tool_call)
        llm_conversation.append(tool_messages_1)
        conversion_rate = float(tool_messages_1.content)
    
    if tool_call["name"] == "convert_base_currency_value":
        tool_call["args"]["conversion_rate"] = conversion_rate
        tool_messages_2 = convert_base_currency_value.invoke(tool_call)
        llm_conversation.append(tool_messages_2)

final_llm_response= llm.invoke(llm_conversation)
print(final_llm_response.content)