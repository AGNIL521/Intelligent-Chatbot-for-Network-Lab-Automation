from langchain_core.prompts import ChatPromptTemplate
from src.ai.llm_factory import get_llm
from src.ai.models import IntentType, UserIntent

def generate_chat_response(prompt_text: str, intent_data: UserIntent, llm_config: dict) -> str:
    """
    Generates a response for general chat or concept explanation intents.
    """
    llm = get_llm(llm_config)
    
    if intent_data.intent_type == IntentType.EXPLAIN_CONCEPT:
        system_prompt = """You are an expert Network Engineering Instructor. 
        Your goal is to explain networking concepts clearly and concisely to students.
        Use analogies where helpful. Provide examples.
        If the user asks about specific protocols (e.g., OSPF, VLANs), explain:
        1. What it is
        2. Why it is used
        3. Basic configuration concepts (if applicable)
        """
    else:
        # General Chat
        system_prompt = """You are a helpful Network Lab Automation Assistant.
        You help users design network topologies and generate configurations.
        Be polite and professional.
        """
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("user", "{input}")
    ])
    
    chain = prompt | llm
    response = chain.invoke({"input": prompt_text})
    
    return response.content
