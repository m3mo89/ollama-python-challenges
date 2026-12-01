# Implementación y evaluación comparativa de modelos locales mediante Ollama y Python
Guillermo Tinoco Ramos — Maestría — 30 de noviembre de 2026

## Introducción y objetivos
Se propone evaluar dos LLM locales en doce retos progresivos, con el fin de integrar un asistente escolar modular. El objetivo es comparar exactitud, rendimiento y cumplimiento de instrucciones, sin atribuir capacidades no verificadas.

## Entorno y metodología
Python 3.12, Ollama, Llama 3.2, Qwen 2.5:3b, Nomic, Pydantic y ChromaDB. Registrar hardware, versiones, cuantización, prompts y carga. Usar entradas equivalentes; medir latencia, exactitud, diversidad y validez según cada tarea. Separar ejecuciones frías y calientes. Utilizar estadística descriptiva, no inferencias poblacionales.

## Desarrollo y resultados pendientes

### Reto 1. Traductor
Objetivo y solución: Mensajes de sistema; cinco frases por modelo.

Procedimiento y análisis: Revisión manual de fidelidad y formato.

Resultados: pendientes de ejecución local. Evidencia prevista: resultados/reto01/<run_id>/traducciones.csv. Código: consultar tabla del README.

### Reto 2. Creatividad
Objetivo y solución: Temperaturas 0, 0.7, 1.5 y semilla 42 a 0.8.

Procedimiento y análisis: Comparar respuestas únicas y repetibilidad.

Resultados: pendientes de ejecución local. Evidencia prevista: resultados/reto02/<run_id>/creatividad.csv. Código: consultar tabla del README.

### Reto 3. Streaming
Objetivo y solución: Medir velocidad, latencia y primer fragmento.

Procedimiento y análisis: Separar carga fría y caliente.

Resultados: pendientes de ejecución local. Evidencia prevista: resultados/reto03/<run_id>/rendimiento.csv. Código: consultar tabla del README.

### Reto 4. Duelo
Objetivo y solución: Seis preguntas con referencias.

Procedimiento y análisis: Calificar manualmente antes de calcular exactitud.

Resultados: pendientes de ejecución local. Evidencia prevista: resultados/reto04/<run_id>/duelo.csv. Código: consultar tabla del README.

### Reto 5. Memoria
Objetivo y solución: Historial local y comandos de terminal.

Procedimiento y análisis: Probar cambio de modelo y reinicio.

Resultados: pendientes de ejecución local. Evidencia prevista: resultados/reto05/<run_id>/conversaciones.jsonl. Código: consultar tabla del README.

### Reto 6. Extractor
Objetivo y solución: Pydantic estricto y variante nullable.

Procedimiento y análisis: Separar validez y exactitud de campos.

Resultados: pendientes de ejecución local. Evidencia prevista: resultados/reto06/<run_id>/extracciones.jsonl. Código: consultar tabla del README.

### Reto 7. Clasificador
Objetivo y solución: 20 mensajes, cuatro categorías, zero y few-shot.

Procedimiento y análisis: Comparar matriz y exactitud.

Resultados: pendientes de ejecución local. Evidencia prevista: resultados/reto07/<run_id>/clasificacion.csv. Código: consultar tabla del README.

### Reto 8. Herramientas
Objetivo y solución: AST restringido y cálculo de fechas.

Procedimiento y análisis: Verificar argumentos y resultados reales.

Resultados: pendientes de ejecución local. Evidencia prevista: resultados/reto08/<run_id>/herramientas.jsonl. Código: consultar tabla del README.

### Reto 9. Embeddings
Objetivo y solución: 15 frases, similitud coseno y prefijos.

Procedimiento y análisis: Revisar relevancia de top 3.

Resultados: pendientes de ejecución local. Evidencia prevista: resultados/reto09/<run_id>/recuperacion.jsonl. Código: consultar tabla del README.

### Reto 10. RAG
Objetivo y solución: Extensión del código docente: modelo configurable y filtro de distancia coseno; validación literal de citas.

Procedimiento y análisis: Se incorporaron los tres PDF proporcionados y se conserva el código original. Comparar ambos modelos con y sin filtro (60 solicitudes); umbral inicial 0.45 pendiente de calibración.

Resultados: pendientes de ejecución local. Evidencia prevista: resultados/reto10/<run_id>/evaluacion_rag.jsonl. Código: consultar tabla del README.

### Reto 11. Juez
Objetivo y solución: Evaluación cruzada y propia con escala 1–5.

Procedimiento y análisis: Se incorporaron diez referencias contrastadas con las páginas de los PDF; evaluación cruzada y autoevaluación.

Resultados: pendientes de ejecución local. Evidencia prevista: resultados/reto11/<run_id>/evaluaciones.jsonl. Código: consultar tabla del README.

### Reto 12. Integrador
Objetivo y solución: CLI modular, historial, rutas y registro.

Procedimiento y análisis: Probar ambos modelos y solicitudes mixtas.

Resultados: pendientes de ejecución local. Evidencia prevista: resultados/reto12/<run_id>/interacciones.jsonl. Código: consultar tabla del README.

## Arquitectura
Monolito modular con Ollama como proceso local y ChromaDB persistente. Diagramas en docs/arquitectura/diagramas.md.

## Discusión, limitaciones y conclusiones
No hay mediciones LLM disponibles. La implementación no acredita todavía la rúbrica. El RAG original se adaptó y las referencias se incorporaron. Falta verificar citas semánticamente en las respuestas generadas, calibrar el filtro y ejecutar los modelos. La vigencia externa de los documentos no se verificó. Los tests deterministas no sustituyen una evaluación de punta a punta.

## Referencias
Enunciado original adjunto. https://github.com/ollama/ollama-python ; https://docs.ollama.com/api ; https://cookbook.chromadb.dev/core/collections/

## Anexos
README, matriz de trazabilidad, diagramas y resultados locales cuando existan.
