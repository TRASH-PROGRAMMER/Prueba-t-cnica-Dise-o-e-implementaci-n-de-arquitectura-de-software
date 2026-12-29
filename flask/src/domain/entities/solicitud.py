from  dataclasses import dataclass
from enum import Enum

class statusSolicitud(str , Enum):
    OPEN = "OPEN"
    IN_PROGRESS = "IN_PROGRESS"
    RESOLVED = "RESOLVED"
    CLOSED = "CLOSED"

class prioridadSolicitud(str , Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"

    

@dataclass
class Solicitud:
    titulo: str
    descripcion: str
    prioridad: prioridadSolicitud
    status: statusSolicitud
    requester: str


