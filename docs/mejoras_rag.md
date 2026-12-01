# Reto 10 — Extensión del RAG docente

Origen: demo_rag-main.zip entregado por el estudiante. Se conservan los tres scripts originales sin cambios en original/demo_rag/ y los PDF sin cambios en data/reglamento/. Se excluyen los archivos del IDE, metadatos macOS y el índice preexistente.

| Elemento | Original | Extensión |
|---|---|---|
| Modelo | llama3.2:3b fijo | argumento --modelo y configuración MODELOS |
| Recuperación | cinco fragmentos | cinco fragmentos, filtro opcional por distancia coseno |
| Abstención | instrucción al LLM | si no quedan fragmentos, no se llama al LLM |
| Fragmentación | 1000/150 | conservada |
| Embeddings | Nomic con prefijos | conservados |
| Citas | archivo, artículo, página | metadatos del índice y extracto literal validado |
| Índice | ruta fija | colección por huella de documentos, reconstrucción si incompleta |

El control sin filtro de R10 usa la misma versión extendida y aísla el efecto del filtro; no equivale a ejecutar el original. Para ejecutar el original de manera independiente, desde la raíz: `python original/demo_rag/rag_reglamento.py indexar data/reglamento` y después `python original/demo_rag/rag_reglamento.py preguntar "Según el Reglamento de Posgrado, ¿cuántas horas mínimas tiene una maestría?"`. Esto crea un índice separado en indice_reglamento/. Requiere descargar llama3.2:3b si no está disponible con ese nombre.

Umbral 0.45 provisional: calibrar con consultas distintas de las quince de evaluación; comparar abstención, relevancia y respaldo. Los metadatos de artículo siguen la heurística original y pueden agrupar artículos o heredar un artículo previo; revisar contra página original. No se valida vigencia externa ni se garantiza ausencia de alucinaciones. No se ha ejecutado inferencia en el entorno de preparación.
