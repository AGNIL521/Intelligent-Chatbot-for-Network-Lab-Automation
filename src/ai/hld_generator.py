from langchain_core.prompts import ChatPromptTemplate
from src.ai.models import UserIntent
from src.ai.hld_models import HLDTopology
from src.ai.llm_factory import get_llm

SYSTEM_PROMPT = """
You are a Network Architect. Your task is to design a High-Level Design (HLD) based on the user's intent and entities.
Return a structured JSON topology containing nodes and links.

Rules:
1. Assign unique IDs to devices (e.g., R1, R2, SW1).
2. Connect them logically based on the requested topology (Ring, Star, Mesh, etc.).
3. If no specific topology is requested, assume a sensible default (e.g., Star for switches, Mesh for routers).
4. Provide a summary explaining the design choice.
"""

def generate_hld(user_intent: UserIntent, llm_config: dict) -> HLDTopology:
    """
    Generates a HLDTopology object based on the user's classified intent.
    """
    llm = get_llm(llm_config)
    structured_llm = llm.with_structured_output(HLDTopology)

    prompt = ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        ("user", "Intent: {intent}\nEntities: {entities}\nProtocols: {protocols}")
    ])

    chain = prompt | structured_llm
    
    # Prepare input data string
    entities_str = ", ".join([f"{d.count}x {d.device_type}" for d in user_intent.devices])
    protocols_str = ", ".join([p.name for p in user_intent.protocols])

    return chain.invoke({
        "intent": user_intent.intent_type.value,
        "entities": entities_str,
        "protocols": protocols_str
    })
