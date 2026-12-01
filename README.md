# Retos Ollama Python
Proyecto académico de maestría — Guillermo Tinoco Ramos. Implementación inicial, pendiente de validación local. No contiene resultados de modelos inventados.

## Instalación en macOS
Instala Ollama desde https://ollama.com/download y abre la aplicación. Usa Python 3.12 preferentemente. Desde la raíz del proyecto:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
ollama pull llama3.2
ollama pull qwen2.5:3b
ollama pull nomic-embed-text
ollama list
python -m experimentos.collect_environment
python -m pytest -q
TEST_OLLAMA=1 python -m pytest tests/test_integration.py -q
pip freeze > requirements-lock.txt
```
Las versiones fijadas son una propuesta compatible con las APIs utilizadas, no un lock comprobado en macOS. Si Qwen cambia, usa `export MODELOS=llama3.2,qwen3:4b` después de descargar la variante. Solo se conecta al servidor local 127.0.0.1.

## Ejecución de retos
Ejecutar desde la raíz. Los resultados se guardan en `resultados/retoNN/<run_id>/`. Para evaluar traducciones y duelo, completa manualmente las columnas calidad/formato y correcta (1/0) en una copia del CSV, conservando el original. No confundas un JSON válido con una extracción correcta.

| Reto | Comando (`python -m ...`) | Resultado |
|---|---|---|
| 12 | `integrador.reto12_asistente` | `resultados/reto12/` |
| 01 | `retos_basicos.reto01_traductor` | `resultados/reto01/` |
| 02 | `retos_basicos.reto02_creatividad` | `resultados/reto02/` |
| 03 | `retos_basicos.reto03_streaming` | `resultados/reto03/` |
| 04 | `retos_basicos.reto04_duelo` | `resultados/reto04/` |
| 05 | `retos_basicos.reto05_chat` | `resultados/reto05/` |
| 06 | `retos_intermedios.reto06_extractor` | `resultados/reto06/` |
| 07 | `retos_intermedios.reto07_clasificador` | `resultados/reto07/` |
| 08 | `retos_intermedios.reto08_herramientas` | `resultados/reto08/` |
| 09 | `retos_intermedios.reto09_embeddings` | `resultados/reto09/` |
| 10 | `retos_intermedios.reto10_rag` | `resultados/reto10/` |
| 11 | `retos_intermedios.reto11_juez` | `resultados/reto11/` |

## Ejecución de experimentos
`python -m experimentos.run_all` ejecuta los retos no interactivos. R5 y R12 se demuestran manualmente. `python -m experimentos.analyze` genera resúmenes de los CSV y JSONL disponibles. Los errores no deben descartarse al calcular tasas de éxito. Para R5 prueba decir tu nombre, cambiar de modelo, preguntar el nombre y reiniciar. Para R12 usa `/modelo qwen2.5:3b`, `/reset`, `/salir`.

## RAG actualizado (R10–R12)
Se conserva el código docente en `original/demo_rag/`. Los tres PDF originales están en `data/reglamento/`; el índice antiguo se excluye para reconstruirlo con las dependencias locales. La extensión `core/rag.py` conserva la fragmentación de 1000 caracteres con solape 150, Nomic, ChromaDB con distancia coseno y K=5. Agrega modelo configurable y filtro de distancia, así como comprobación literal de citas. El mismo servicio se usa en R11 y R12.

```bash
python -m retos_intermedios.reto10_rag indexar
python -m retos_intermedios.reto10_rag preguntar "Según el Reglamento de Posgrado, ¿cuál es la calificación mínima para aprobar?" --modelo llama3.2
python -m retos_intermedios.reto10_rag preguntar "Según el Reglamento de Posgrado, ¿cuál es la calificación mínima para aprobar?" --modelo qwen2.5:3b
python -m retos_intermedios.reto10_rag evaluar --umbral 0.45
python -m retos_intermedios.reto11_juez
python -m integrador.reto12_asistente
```

R10 compara ambos modelos con y sin filtro (60 consultas). Es un control del filtro en la versión modificada, no una medición íntegra del código original. `RAG_DISTANCE=0.45` es un umbral inicial no calibrado. Las 15 referencias están en `data/test_cases/reglamento.json` (10 directas, 2 combinadas y 3 controles fuera del dominio). Los jueces usan las primeras diez. Las páginas son físicas del PDF, desde 1. Verifica manualmente si las citas respaldan todas las afirmaciones y si los artículos atribuidos por el fragmentador son correctos; la coincidencia literal no garantiza respaldo semántico. No se comprobó vigencia normativa externa. No publiques documentos restringidos ni datos personales.

## Estructura
- `core/`: servicios y funciones reutilizables.
- `retos_basicos/`, `retos_intermedios/`, `integrador/`: puntos de entrada.
- `data/`: datos sintéticos de prueba y documentos proporcionados.
- `experimentos/`: ejecución, recopilación de entorno y análisis.
- `tests/`: pruebas deterministas y de integración optativa.
- `docs/`: enunciado, trazabilidad, reporte y diagramas.
- `resultados/`: evidencia real generada localmente.

## Git
`git init`, `git add .`, `git commit -m "Implementación inicial"`. Crea un repositorio GitHub privado y conecta el remoto siguiendo sus instrucciones. Publica solo archivos autorizados. No se ha creado un repositorio remoto.

## Referencias
https://github.com/ollama/ollama-python ; https://docs.ollama.com/api ; https://docs.ollama.com/capabilities/tool-calling ; https://cookbook.chromadb.dev/core/collections/

## Diagnóstico de integración (revisión del clasificador)
Las pruebas `test_connection`, `test_structured_output` y `test_local` distinguen conectividad, esquema y exactitud semántica. `test_local` utiliza el mismo clasificador que R7 y R12; conserva la categoría esperada `tramite` para «Solicito constancia». Se mejoraron las definiciones de categorías sin reglas de sustitución ni ejemplos en el modo zero-shot. La corrección semántica con modelos reales sigue pendiente de validación. Ejecuta `TEST_OLLAMA=1 python -m pytest tests/test_integration.py -v` y vuelve a ejecutar R7 para medir el efecto del cambio. Conserva los resultados previos como línea base; no compares como si fueran el mismo prompt. El reporte PDF incluido corresponde a la revisión previa; esta nota documenta la modificación posterior.
