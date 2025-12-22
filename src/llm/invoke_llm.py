
from src.utils.config import LLM_API_KEY,OUTPUT_PARSER_MODEL
from pydantic import BaseModel,ValidationError
from groq import Groq

import json

chat_log=[]


# import json
# from groq import Groq
# from pydantic import ValidationError

def llm_call(
    user_question: str,
    system_prompt: str,
    response_format_schema,
    max_retries: int = 3
):
    client = Groq(api_key=LLM_API_KEY)

    last_error = None

    for attempt in range(1, max_retries + 1):

        try:
            # print("<<Try>>",attempt)
            system_chat = {
                "role": "system",
                "content": system_prompt
            }

            chat_log.append(system_chat)
            chat_log.append({"role": "user", "content": user_question})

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

            return model_output.model_dump()

        except (json.JSONDecodeError, ValidationError, KeyError) as e:
            last_error = e
            print(f"Retry {attempt}/{max_retries} failed due to invalid JSON")

    raise RuntimeError(
        "LLM failed to produce valid JSON after 3 retries"
    ) from last_error

# def llm_call(
#         user_question:str,
#         system_prompt: str,
#         response_format_schema
#     ):
    
#     client = Groq(api_key=LLM_API_KEY)
#     system_chat = {
#         "role": "system",
#         "content": system_prompt
#     }

#     chat_log.append(system_chat)
    
#     chat_log.append({"role":"user","content":user_question})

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
#         temperature=0.6,
#         max_completion_tokens=8192,
#         top_p=1,
#         stream=False,
#     )

#     model_output = response_format_schema.model_validate(
#         json.loads(completion.choices[0].message.content)
#     )   

#     result=model_output.model_dump()

#     return result
