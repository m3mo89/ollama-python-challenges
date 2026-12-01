from core.common import structured
from core.schemas import Categoria,Intencion
SYSTEM = """Eres un clasificador de mensajes de alumnos. Clasifica la solicitud actual por su intención principal.
Usa exactamente una de estas etiquetas, sin acentos ni espacios:
- tramite: solicitud de emisión, entrega, renovación o gestión de documentos, constancias, certificados, inscripciones o servicios administrativos, incluso si se expresa de forma breve.
- duda_academica: pregunta sobre materias, calificaciones, evaluaciones, créditos, requisitos académicos o reglas de estudio.
- queja: expresión de inconformidad, denuncia o reclamo por un servicio o situación; no una solicitud administrativa neutral.
- otro: mensaje que no corresponde a ninguna de las tres categorías anteriores.
Si hay historial, úsalo solo para interpretar la solicitud actual, no para clasificar mensajes anteriores.
Devuelve exclusivamente un objeto JSON con el campo categoria y una de las cuatro etiquetas permitidas. No respondas a la solicitud del alumno."""

def classify(model, q, examples=''):
    system = SYSTEM + ('\n' + examples if examples else '')
    return structured(model, q, Categoria, system).categoria

def intent(model,q): return structured(model,q,Intencion,'Determina si pide cálculo aritmético o de fechas (herramienta) y si necesita hechos del reglamento (normativa). Ambos pueden ser verdaderos.')
def route(category,tool,norm):
    rag=norm or category in ('tramite','duda_academica')
    return 'mixta' if rag and tool else 'rag' if rag else 'tools' if tool else 'orientacion'
