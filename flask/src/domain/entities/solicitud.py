from  dataclasses import dataclass
from enum import Enum

# clase para definir los estados de la solicitud
class StatusSolicitud(str , Enum):
    OPEN = "OPEN"
    IN_PROGRESS = "IN_PROGRESS"
    RESOLVED = "RESOLVED"
    CLOSED = "CLOSED"

# clase para definir las prioridades de la solicitud
class PrioridadSolicitud(str , Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"

    
# clase para definir la entidad solicitud
@dataclass
class Solicitud:
    titulo: str
    descripcion: str
    prioridad: PrioridadSolicitud
    status: StatusSolicitud
    requester: str


# método para validar  que exste la solicitud
    def validate(self) -> None:
        self._validate_descripcion()
        self._validate_status()
        self._validate_prioridad()
        self._validate_requester()
        self._validate_titulo ()
        self._validate_status()

    # método para validar la descripción de la solicitud
    def _validate_descripcion(self) -> None:
          if not self.descripcion:
               raise ValueError("La descripción no puede estar vacía.")
          if len(self.descripcion) < 10:
               raise ValueError("La descripción debe tener al menos 10 caracteres.")

# método para validar el estado de la solicitud
    def _validate_status(self) -> None:
        if self.status not in StatusSolicitud:
            raise ValueError(f"Estado inválido: {self.status}. Los estados válidos son: {[status.value for status in StatusSolicitud]}")

# método para validar la prioridad de la solicitud
    def _validate_prioridad(self) -> None:
        if self.prioridad not in PrioridadSolicitud:
            raise ValueError(f"Prioridad inválida: {self.prioridad}. Las prioridades válidas son: {[prioridad.value for prioridad in PrioridadSolicitud]}")
        
    def _validate_requester(self) -> None:
        if not self.requester:
            raise ValueError("El solicitante no puede estar vacío.")
        if len(self.requester) < 3:
            raise ValueError("El solicitante debe tener al menos 3 caracteres.")   

    def _validate_titulo(self) -> None:
        if not self.titulo:
            raise ValueError("El título no puede estar vacío.")
        if len(self.titulo) < 5:
            raise ValueError("El título debe tener al menos 5 caracteres.") 


    def __post_init__(self) -> None:
        self.prioridad = PrioridadSolicitud(self.prioridad)
        self.status = StatusSolicitud(self.status)
   
    # metodo para convertir la entidad solicitud a un diccionario
    def to_dict(self)-> dict:
        return {
            "titulo": self.titulo,
            "descripcion": self.descripcion,
            "prioridad": self.prioridad.value,
            "status": self.status.value,
            "requester": self.requester
        }




