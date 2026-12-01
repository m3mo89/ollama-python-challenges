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

## Dependencias pendientes (R10–R12)
No se recibió el proyecto original `ollama-rag/rag_reglamento.py` ni el reglamento. `core/rag.py` es una alternativa provisional independiente, no una modificación acreditada del original. Coloca el PDF auténtico en `data/reglamento/`, completa `data/test_cases/reglamento.json` y revisa/adapta el proyecto original antes de presentar R10. Las primeras 10 referencias deben tener respuestas verificadas; agrega 2 preguntas multifuente y 3 no respondibles. Usa referencias explícitas para preguntas no respondibles. El umbral inicial `RAG_DISTANCE=0.45` es provisional: calibra con consultas independientes. La validación de citas verifica extractos literales, no implica que toda afirmación esté respaldada: revisa manualmente. Si un PDF carece de texto extraíble, necesitará OCR verificado. No publicar reglamentos restringidos o datos personales.

## Estructura
- `core/`: servicios y funciones reutilizables.
- `retos_basicos/`, `retos_intermedios/`, `integrador/`: puntos de entrada.
- `data/`: datos sintéticos de prueba y documentos por añadir.
- `experimentos/`: ejecución, recopilación de entorno y análisis.
- `tests/`: pruebas deterministas y de integración optativa.
- `docs/`: enunciado, trazabilidad, reporte y diagramas.
- `resultados/`: evidencia real generada localmente.

## Git
`git init`, `git add .`, `git commit -m "Implementación inicial"`. Crea un repositorio GitHub privado y conecta el remoto siguiendo sus instrucciones. Publica solo archivos autorizados. No se ha creado un repositorio remoto.

## Referencias
https://github.com/ollama/ollama-python ; https://docs.ollama.com/api ; https://docs.ollama.com/capabilities/tool-calling ; https://cookbook.chromadb.dev/core/collections/
