
from ...domain.entities.solicitud import Solicitud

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


class UpdateTicketStatusUseCase:
    def __init__(self, solicitud_repository):
        self.solicitud_repository = solicitud_repository

    def execute(self, ticket_id, new_status):
        # Obtener la solicitud por ID
        solicitud = self.solicitud_repository.get_by_id(ticket_id)
        
        if not solicitud:
            raise ValueError(f"No se encontró la solicitud con ID {ticket_id}")
        
        # Actualizar el estado de la solicitud
        solicitud.status = new_status
        
        # Validar la solicitud actualizada
        solicitud.validate()
        
        # Guardar los cambios en el repositorio
        self.solicitud_repository.update(solicitud)
        
        return solicitud.to_dict()