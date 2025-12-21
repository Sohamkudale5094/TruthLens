
from src.utils.config import LLM_API_KEY,OUTPUT_PARSER_MODEL
from pydantic import BaseModel
from groq import Groq

import json

chat_log=[]





# def llm_call(
#     user_question: str=None,
#     system_prompt: str=None,
#     response_format_schema: type[BaseModel]=None
# ):
#     if response_format_schema is None:
#         raise ValueError("response_format_schema is required")

#     client = Groq(api_key=LLM_API_KEY)

#     chat_log = []
#     chat_log.append({"role": "system", "content": system_prompt})
#     chat_log.append({"role": "user", "content": user_question})

#     completion = client.chat.completions.create(
#         model=OUTPUT_PARSER_MODEL,
#         messages=chat_log,
#         response_format={
#             "type": "json_schema",
#             "json_schema": {
#                 "name": "model_output",
#                 "schema": response_format_schema.model_json_schema()
#             }
#         },
#         temperature=0,
#         max_completion_tokens=8192,
#     )

#     model_output = response_format_schema.model_validate(
#         json.loads(completion.choices[0].message.content)
#     )

#     return model_output.model_dump()



def llm_call(
        user_question:str,
        system_prompt: str,
        response_format_schema
    ):
    
    client = Groq(api_key=LLM_API_KEY)
    system_chat = {
        "role": "system",
        "content": system_prompt
    }

    chat_log.append(system_chat)
    
    chat_log.append({"role":"user","content":user_question})

    completion = client.chat.completions.create(
        model=OUTPUT_PARSER_MODEL,
        messages=chat_log,
        response_format={
            "type": "json_schema",
            "json_schema": {
                "name": "model_output",
                "schema": response_format_schema.model_json_schema()
            }
        },
        temperature=0.6,
        max_completion_tokens=8192,
        top_p=1,
        stream=False,
    )

    model_output = response_format_schema.model_validate(
        json.loads(completion.choices[0].message.content)
    )   

    result=model_output.model_dump()

    return result
