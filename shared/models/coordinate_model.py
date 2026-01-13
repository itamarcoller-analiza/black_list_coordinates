from pydantic import BaseModel, Field
from typing import Annotated
from pydantic_extra_types.coordinate import Coordinate
from pydantic.networks import IPvAnyAddress


class IP(BaseModel):
    ip_address:  Annotated[IPvAnyAddress, Field(..., description="IP Address")]

class Location(BaseModel):
    coordinate: Annotated[Coordinate, Field(..., description="Geographical coordinate")]
    ip: Annotated[IP, Field(..., description="IP Address Model")]
    
    
