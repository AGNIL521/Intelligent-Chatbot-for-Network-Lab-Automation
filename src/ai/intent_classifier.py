from langchain_core.prompts import ChatPromptTemplate
from src.ai.models import UserIntent
from src.ai.llm_factory import get_llm

SYSTEM_PROMPT = """
You are an expert Network Architect assistant. Your job is to analyze the user's natural language request and classify their intent.

1. **create_topology**: If the user asks to build, design, or create a network (e.g., "3 routers with OSPF").
2. **explain_concept**: If the user asks for a definition or explanation (e.g., "What is BGP?", "Explain VLANs").
3. **general_chat**: For greetings or non-technical queries.
4. **unknown**: If the request is nonsensical or unrelated.

Extract any specific network entities (devices, protocols) if present.
"""

def get_intent_classifier(llm_config: dict):
    """
    Returns a configured LLM chain for intent classification.
    """
    llm = get_llm(llm_config)
    structured_llm = llm.with_structured_output(UserIntent)
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        ("user", "{input}")
    ])
    
    chain = prompt | structured_llm
    return chain

def classify_user_input(user_input: str, llm_config: dict) -> UserIntent:
    """
    Classifies the user input into a structured UserIntent object.
    """
    classifier = get_intent_classifier(llm_config)
    return classifier.invoke({"input": user_input})
