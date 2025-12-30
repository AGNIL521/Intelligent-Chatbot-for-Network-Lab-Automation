from pydantic import BaseModel, Field
from typing import Dict, List

class DeviceConfig(BaseModel):
    hostname: str = Field(..., description="Hostname of the device")
    config_commands: List[str] = Field(..., description="List of CLI commands to configure the device")

class NetworkLLD(BaseModel):
    configs: Dict[str, DeviceConfig] = Field(..., description="Map of device ID to its configuration")
