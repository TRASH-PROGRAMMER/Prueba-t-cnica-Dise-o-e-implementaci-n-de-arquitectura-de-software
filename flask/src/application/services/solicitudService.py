
from flask.src.domain.entities.solicitud import Solicitud

class CreateTicketUseCase:
    def __init__(self, solicitud_repository):
        self.solicitud_repository = solicitud_repository

    def execute(self, solicitud_data):
        # Crear una instancia de Solicitud
        solicitud = Solicitud(**solicitud_data)
        
        # Validar la solicitud
        solicitud.validate()
        
        # Guardar la solicitud en el repositorio
        self.solicitud_repository.save(solicitud)
        
        return solicitud.to_dict()
    