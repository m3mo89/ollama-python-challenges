from core.common import structured
from core.schemas import Categoria,Intencion
SYSTEM='Clasifica mensajes escolares: tramite (procedimiento administrativo), duda_academica (estudios y reglas académicas), queja (inconformidad), otro (resto).'
def classify(model,q,examples=''): return structured(model,q,Categoria,SYSTEM+'\n'+examples).categoria
def intent(model,q): return structured(model,q,Intencion,'Determina si pide cálculo aritmético o de fechas (herramienta) y si necesita hechos del reglamento (normativa). Ambos pueden ser verdaderos.')
def route(category,tool,norm):
    rag=norm or category in ('tramite','duda_academica')
    return 'mixta' if rag and tool else 'rag' if rag else 'tools' if tool else 'orientacion'
