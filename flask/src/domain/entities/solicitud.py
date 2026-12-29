from  dataclasses import dataclass
from enum import Enum

# clase para definir los estados de la solicitud
class statusSolicitud(str , Enum):
    OPEN = "OPEN"
    IN_PROGRESS = "IN_PROGRESS"
    RESOLVED = "RESOLVED"
    CLOSED = "CLOSED"

# clase para definir las prioridades de la solicitud
class prioridadSolicitud(str , Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"

    
# clase para definir la entidad solicitud
@dataclass
class Solicitud:
    titulo: str
    descripcion: str
    prioridad: prioridadSolicitud
    status: statusSolicitud
    requester: str

    # metodo para convertir la entidad solicitud a un diccionario
    @property
    def to_dict(self):
        return {
            "titulo": self.titulo,
            "descripcion": self.descripcion,
            "prioridad": self.prioridad.value,
            "status": self.status.value,
            "requester": self.requester
        }




