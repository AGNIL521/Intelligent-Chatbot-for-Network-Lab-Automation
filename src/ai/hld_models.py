from pydantic import BaseModel, Field
from typing import List, Optional

class HLDNode(BaseModel):
    id: str = Field(..., description="Unique identifier for the device (e.g., R1)")
    type: str = Field(..., description="Device type: Router, Switch, Firewall")
    label: str = Field(..., description="Display name")

class HLDLink(BaseModel):
    source: str = Field(..., description="Source device ID")
    target: str = Field(..., description="Target device ID")
    label: Optional[str] = Field(None, description="Link label (e.g., subnet 10.0.0.0/24)")

class HLDTopology(BaseModel):
    nodes: List[HLDNode] = Field(..., description="List of network devices")
    links: List[HLDLink] = Field(..., description="List of connections between devices")
    summary: str = Field(..., description="Brief explanation of the topology design")
