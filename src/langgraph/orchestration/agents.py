
from src.llm.invoke_llm import llm_call
from src.services.chat import ChatService
from src.llm.llm_schemas import ResponseFormat,FinalAnswer
from src.services.create_embedding import generate_embedding
from src.services.semantic_search import search_summary_table,search_embeddings_table
from src.llm.prompt import ModelPrompt
from src.langgraph.orchestration.state_schema import ChatState
chat_service=ChatService()



def supervisor(state: ChatState):

    # system_prompt = ModelPrompt.CheckGreeting.value.format(USER_QUESTION=state["user_question"])

    result = llm_call(
        state["user_question"],
        ModelPrompt.SupervisorPrompt.value,
        ResponseFormat
    )
    # print("supervisor",result)
    agent_name=result["response"]

    print("agent_required",agent_name)

    state["route"]=agent_name
    return state



def generate_answer(state: ChatState):
    print("Entered rag agent")
    chat_history=state["chat_history"]

    system_prompt=ModelPrompt.ChatSummary.value.format(CHAT_HISTORY=chat_history)
    chat_summary=llm_call("summarize",system_prompt,ResponseFormat)
    print("SUMMARYYY",chat_summary) 
    
    last_chat=chat_history[-2:]

    print("CHAT_HISTOY",chat_history)
    print("LASTTTT_CHAT",last_chat)

    system_prompt = ModelPrompt.QuestionRephrase.value.format(LAST_CHAT=last_chat,CHAT_HISTORY=chat_summary)

    print(system_prompt,"Question Rephrase")

    result = llm_call(
        state["user_question"],
        system_prompt,
        ResponseFormat
    )


 

    state["rephrased_question"] = result["response"]

    print("Rephrased question",state["rephrased_question"])


    embedded_question = generate_embedding(state["rephrased_question"])
    summary_info=search_summary_table(embedded_question)

    # print("RETRIVED CHUNKS",summary_info)

    doc_ids=[row[0] for row in summary_info]
    relevant_chunks=search_embeddings_table(embedded_question,doc_ids)


    print("CHUNKS_FOR REFERENCE",relevant_chunks)
    state["retrieved_chunks"]=relevant_chunks


    if summary_info==[]:
        state["route"]="fallback_agent"

    if relevant_chunks==[]:
        state["route"]="fallback_agent"
        
    else:
        state["route"]="END"

    
    system_prompt = ModelPrompt.FinalAnswer1.value.format(
        CONTEXT=state["retrieved_chunks"]
    )

    result = llm_call(
        state["rephrased_question"],
        system_prompt,
        FinalAnswer
        
    )
    print("FINALLLLLLL",result)

    state["final_answer"] = result

    return state



def greeting_agent(state: ChatState):
    print("Entered greeting agent")

    # user_question=state["user_question"]
    # system_prompt=ModelPrompt.Greeting_LLM.value.format(USER_QUESTION=user_question)
    llm_greeting= llm_call(
        state["user_question"],
        ModelPrompt.Greeting_LLM.value,
        ResponseFormat
    )

    state["final_answer"] = {"answer":llm_greeting["response"]}
    return state



def fallback_agent(state: ChatState):
    print("Entered fallback agent")
    state["final_answer"] = {"answer":"I can only answer questions related to your uploaded documents."}
    return state




# [(UUID('24c3d535-9f10-4ab9-8621-391dd26d3f65'), 0.7666398793482974), (UUID('3c96a1e7-6a19-453c-b303-7427b2f4322f'), 0.7594943725610712)]

# [(UUID('3865c105-848a-40cd-aa57-c1fd1174d6eb'), 0.5131770372390747)]