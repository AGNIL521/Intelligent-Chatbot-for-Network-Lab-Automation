from pydantic import BaseModel, Field
from typing import List, Optional
from enum import Enum

class IntentType(str, Enum):
    CREATE_TOPOLOGY = "create_topology"
    EXPLAIN_CONCEPT = "explain_concept"
    GENERAL_CHAT = "general_chat"
    UNKNOWN = "unknown"

class NetworkDevice(BaseModel):
    device_type: str = Field(..., description="The type of device (e.g., router, switch, firewall)")
    count: int = Field(1, description="Number of devices of this type")
    name_prefix: Optional[str] = Field(None, description="Prefix for naming (e.g., 'R' for R1, R2)")

class NetworkProtocol(BaseModel):
    name: str = Field(..., description="Name of the protocol (e.g., OSPF, BGP, VLAN)")
    details: Optional[str] = Field(None, description="Specific details like Area ID or AS Number")

class UserIntent(BaseModel):
    intent_type: IntentType = Field(..., description="The classification of the user's request")
    devices: List[NetworkDevice] = Field(default_factory=list, description="List of network devices mentioned")
    protocols: List[NetworkProtocol] = Field(default_factory=list, description="List of protocols mentioned")
    topology_description: Optional[str] = Field(None, description="A brief summary of the requested topology structure (e.g., 'Ring', 'Star', 'Hub-and-Spoke')")
    reasoning: str = Field(..., description="Brief explanation of why this intent was chosen")
