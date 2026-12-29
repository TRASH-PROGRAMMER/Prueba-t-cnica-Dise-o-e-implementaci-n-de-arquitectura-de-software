from  dataclasses import dataclass
from enum import Enum

class statusSolicitud(str , Enum):
    Ke
    


@dataclass
class Solicitud:
    titulo: str
    descripcion: str
    prioridad: str
    status: str
    requester: str


