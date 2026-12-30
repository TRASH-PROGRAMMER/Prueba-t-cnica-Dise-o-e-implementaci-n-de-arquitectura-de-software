# Gestiona la persistencia de las solicitudes en la base de datos utilizando SQLAlchemy.
import re
from typing import List, Optional
from uuid import UUID

from sqlalchemy import exists, or_
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Query, Session

from domain.entities.solicitud import Solicitud


def validate_solicitud(solicitud: Solicitud) -> None:
    """
    Valida los datos de la solicitud antes de guardarla en la base de datos.
    Lanza una excepción si los datos no son válidos.
    """
    if not solicitud.title or not solicitud.description:
        raise ValueError("El título y la descripción son obligatorios.")
    
    if len(solicitud.title) > 100:
        raise ValueError("El título no puede tener más de 100 caracteres.")
    
    if len(solicitud.description) > 500:
        raise ValueError("La descripción no puede tener más de 500 caracteres.")
    
    if solicitud.status not in ["open", "in_progress", "closed"]:
        raise ValueError("El estado de la solicitud debe ser 'open', 'in_progress' o 'closed'.")



def
