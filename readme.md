# 1. Contexto del problema

Una empresa tiene dificultades para gestionar las solicitudes de soporte técnico de sus empleados.

Actualmente, las solicitudes se reciben mediante mensajes y correos electrónicos. Esto provoca:
- Pérdida de solicitudes.
- Falta de seguimiento.
- Duplicación de registros.
- Dificultad para conocer el estado de cada solicitud.
- Falta de control sobre los responsables.
La empresa necesita un sistema sencillo que permita registrar, consultar, actualizar y administrar solicitudes de soporte.

# 2. Requerimientos funcionales

El candidato debe desarrollar los siguientes módulos:

Código	Requerimiento	Prioridad
RF01	Registrar una solicitud de soporte.	Alta
RF02	Consultar todas las solicitudes.	Alta
RF03	Consultar una solicitud por ID.	Alta
RF04	Actualizar el estado de una solicitud.	Alta
RF05	Eliminar una solicitud.	Media
RF06	Filtrar solicitudes por estado.	Media

# 3. Datos de una solicitud
Cada solicitud debe contener:

{
  "title": "Error al iniciar sesión",
  "description": "El usuario no puede ingresar al sistema",
  "priority": "HIGH",
  "status": "OPEN",
  "requester": "Juan Pérez"
}


Estados permitidos:
- OPEN
- IN_PROGRESS
- RESOLVED
- CLOSED

Prioridades permitidas:
- LOW
- MEDIUM
- HIGH
# 4. Requisitos de arquitectura

El candidato debe utilizar una arquitectura organizada. Puede elegir entre:
- Arquitectura en capas.
- Arquitectura limpia (Clean Architecture).
- Arquitectura hexagonal.

Restricción: No se permite desarrollar toda la aplicación dentro de un único archivo o colocar toda la lógica en los controladores.


La solución debe separar como mínimo:

Estructura arquitectónica esperada:

Presentation / Controllers

Recibe solicitudes HTTP y devuelve respuestas.

Application / Services

Contiene los casos de uso y coordina las operaciones.

Domain / Entities

Define entidades, reglas y estados del negocio.

Infrastructure / Repository

Gestiona la persistencia y conexión con la base de datos.


El candidato debe demostrar:
1. Separación de responsabilidades.
2. Bajo acoplamiento.
3. Código reutilizable.
4. Validación de datos.
5. Manejo de excepciones.
6. Uso de interfaces o contratos cuando corresponda.

# 5. Tecnologías permitidas
El candidato puede seleccionar una combinación de tecnologías:

Componente	Tecnologías.

Backend: Python, Java, Node.js, C#,

Base de datos:	PostgreSQL, MSQL, SQLite,

API	REST,

Documentación: 	Swagger / OpenAPI,

Control de versiones:	Git / GitHub,

Testing:	Pytest, JUnit, Jest u otro,

No es obligatorio desarrollar frontend.

# 6. Reglas y límites de la prueba
Reglas obligatorias:
Estas condiciones deben respetarse durante el desarrollo.

Regla	Límite:
Tiempo	Máximo 6 horas

Integrantes	1 persona

Microservicios:	No permitidos

Arquitectura:	Una sola aplicación modular

Base de datos:	Una sola base de datos

CRUD: Obligatorio

API REST:	Obligatoria

Docker:	Opcional
Autenticación:	No obligatoria

Frontend:	No obligatorio

Pruebas unitarias:	Mínimo 3

Documentación:	README obligatorio

Restricciones adicionales:
- No se permite copiar un proyecto completo de Internet.
- Se permite consultar documentación oficial.
- Se permite utilizar bibliotecas y frameworks.
- No se permite utilizar código generado automáticamente sin comprenderlo.
- No se permite guardar los datos únicamente en variables o listas en memoria.
- No se permite acceder directamente a la base de datos desde los controladores.
- No se permite devolver errores internos o credenciales en las respuestas HTTP.
- El candidato debe poder explicar su propio código.

# 7. Endpoints obligatorios

| Método | Endpoint | Resultado esperado |
|---|---|---|
| POST | `/api/tickets` | Crear solicitud |
| GET | `/api/tickets` | Listar solicitudes |
| GET | `/api/tickets/{id}` | Consultar solicitud por ID |
| PUT | `/api/tickets/{id}/status` | Actualizar estado de la solicitud |
| DELETE | `/api/tickets/{id}` | Eliminar solicitud |
| GET | `/api/tickets?status=OPEN` | Filtrar por estado|

# 8. Reglas de negocio
El candidato debe implementar estas reglas:
1. El título no puede estar vacío.
2. La descripción debe tener al menos 10 caracteres.
3. La prioridad debe pertenecer a los valores permitidos.
4. No se puede actualizar una solicitud que no existe.
5. Una solicitud CLOSED no puede volver a IN_PROGRESS.
6. No se puede eliminar una solicitud inexistente.
7. Casos de prueba obligatorios
El candidato debe demostrar que su sistema responde correctamente.
Caso	Entrada	Resultado
Crear solicitud	Datos válidos	HTTP 201
Crear solicitud	Título vacío	HTTP 400
Consultar ID	ID inexistente	HTTP 404
Actualizar estado	Estado válido	HTTP 200
Actualizar estado	Estado inválido	HTTP 400
Eliminar	ID existente	HTTP 200 o 204

# 9. Entregables
El candidato debe entregar:
- [ ] Repositorio GitHub.
- [ ] Código fuente organizado.
- [ ] Base de datos y migraciones o mecanismo de inicialización.
- [ ] API funcional.
- [ ] Documentación README.
- [ ] Diagrama de arquitectura.
- [ ] Diagrama entidad-relación.
- [ ] Mínimo 3 pruebas unitarias.
- [ ] Evidencias de ejecución de los endpoints.
- [ ] Instrucciones para ejecutar el proyecto.

# 10. Evaluación técnica
Esta será la rúbrica que utilizará el evaluador.
Criterio	Puntos
Diseño de arquitectura	20
Separación de responsabilidades	15
Implementación de API REST	15
Modelado de datos	10
Reglas de negocio	10
Manejo de errores y validaciones	10
Pruebas unitarias	10
Documentación y Git	5
Explicación técnica	5
Total	100
Escala de resultados
90–100

Excelente

Demuestra dominio sólido para su nivel.

Excelente

80–89

Bueno

Tiene buenas bases de arquitectura y desarrollo.

Bueno

70–79

Aceptable

Cumple lo esencial, pero necesita mejorar.

Aceptable

60–69

Insuficiente

Presenta deficiencias importantes.

Insuficiente

0–59

No aprobado

No cumple los requisitos fundamentales.

No aprobado



# 11. Preguntas de defensa técnica
Al terminar el desarrollo, el evaluador debe realizar estas preguntas:
1. ¿Por qué elegiste esa arquitectura?
2. ¿Qué responsabilidad tiene cada capa?
3. ¿Qué pasaría si mañana cambiamos PostgreSQL por MySQL?
4. ¿Por qué no colocaste toda la lógica en el controlador?
5. ¿Cómo evitarías que dos usuarios actualicen simultáneamente una solicitud?
6. ¿Cómo manejarías un error de conexión con la base de datos?
7. ¿Qué cambiarías si el sistema creciera de 100 a 100.000 solicitudes?
8. ¿Qué diferencia existe entre una entidad y un DTO?