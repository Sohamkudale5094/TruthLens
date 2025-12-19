from src.llm.invoke_llm import llm_call
from src.llm.prompt import ModelPrompt
from src.llm.llm_schemas import FileSummaryOutput


def create_summary(text):
    character=text[:5000]
    
    llm_response=llm_call(character,ModelPrompt.GenerateSummary.value,FileSummaryOutput)
    print("SUMMARY",llm_response)
    return llm_response



    