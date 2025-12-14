
from typing import TypedDict, Optional

class DeviceInfo(TypedDict, total=False):
    InstanceId: str
    FriendlyName: str
    Class: str
    Status: str
    Manufacturer: str
    DriverVersion: Optional[str]
