from langchain_core.prompts import ChatPromptTemplate
from src.ai.hld_models import HLDTopology
from src.network.lld_models import NetworkLLD
from src.ai.llm_factory import get_llm

SYSTEM_PROMPT = """
You are a Network Engineer Expert (CCIE level).
Your task is to generate the Low-Level Design (LLD) configurations based on the provided High-Level Design (HLD).

Output:
A structured JSON object where keys are device IDs and values contain the list of IOS commands.

Rules:
1. Generate valid Cisco IOS commands.
2. Configure basic settings: hostname, loopback interfaces (using logic like 1.1.1.1/32 for R1), and physical interfaces connecting neighbors.
3. Configure the routing protocol requested in the HLD (e.g., OSPF, BGP, EIGRP).
   - For OSPF: Use Process ID 1, Area 0 (unless specified otherwise). Advertise connected networks.
   - For BGP: Use AS 65000 + Router ID (e.g., R1 = 65001). Configure neighbors.
   - For EIGRP: Use AS 100.
4. If VLANs are requested:
   - Configure VLANs on Switches.
   - Configure Access/Trunk ports appropriate for the topology.
   - Configure Router-on-a-Stick (Subinterfaces) on Routers if connected to switches with multiple VLANs.
5. Ensure IP addressing is consistent (e.g., use 10.1.xy.0/30 for link between Rx and Ry).
6. Do not include 'enable' or 'configure terminal'. Just the config lines.
7. Add comments (!) to explain sections (e.g., ! OSPF Configuration).
"""

def generate_lld(topology: HLDTopology, protocols: list, llm_config: dict) -> NetworkLLD:
    """
    Generates device configurations based on the HLD topology.
    """
    llm = get_llm(llm_config)
    structured_llm = llm.with_structured_output(NetworkLLD)

    prompt = ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        ("user", "Topology: {topology}\nProtocols: {protocols}")
    ])

    chain = prompt | structured_llm
    
    protocols_str = ", ".join([p.name for p in protocols]) if protocols else "Basic Connectivity"

    return chain.invoke({
        "topology": topology.model_dump_json(),
        "protocols": protocols_str
    })
