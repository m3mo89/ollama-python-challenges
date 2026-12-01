# Trazabilidad y revisión de la rúbrica
Estado: pendiente de ejecución con Ollama. Los 15 tests unitarios pasaron en el entorno de preparación; 2 tests de integración omitidos.

| Reto | Componente | Verificación | Rúbrica relacionada |
|---|---|---|---|
| 1 | challenges.traducir | 5 frases x 2, revisión manual | comparación |
| 2 | challenges.r2 | 40 generaciones, tabla y diversidad | comparación |
| 3 | challenges.r3 | streaming, tokens/s y TTFT | comparación |
| 4 | challenges.r4 | 12 respuestas calificadas | comparación |
| 5 | conversation | tests y sesiones de cambio | funcionamiento |
| 6 | schemas, challenges.r6 | 5 casos x 2 por esquema | comparación |
| 7 | classifier | 20 mensajes x 2 por modo, matriz | enrutamiento |
| 8 | tools | tests, trazas y errores | enrutamiento |
| 9 | embeddings | test coseno y top 3 | comparación |
| 10 | rag | original y tres PDF incluidos; filtro, citas y evaluación pendientes de inferencia | citas |
| 11 | challenges.r11 | 10 referencias reales, 40 juicios previstos | comparación |
| 12 | integrador | pruebas manuales y JSONL | funcionamiento, citas, rutas |

- [ ] 30 puntos: ejecución punta a punta con ambos modelos.
- [ ] 25 puntos: citas verificadas y ausencia de invenciones.
- [ ] 20 puntos: rutas correctas y herramientas ejecutadas.
- [ ] 15 puntos: comparación documentada con datos reales.
- [ ] 10 puntos: legibilidad e instrucciones verificadas.

No se asigna calificación antes de ejecutar. Extras implementados: diversidad, TTFT, nullable, few-shot, prefijos y autoevaluación. Otros extras no implementados: idioma de origen, razonamiento del duelo, prueba automatizada del límite del historial (el componente sí permite configurarlo), evaluación humana del juez. La prueba unitaria del límite sí existe; falta el experimento conversacional con LLM.
