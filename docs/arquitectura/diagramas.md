# Diagramas versionables
## Componentes
```mermaid
flowchart TD
CLI --> Conversation
CLI --> Classifier
Classifier --> Router
Router --> RAG
Router --> Tools
Router --> Logger
RAG --> ChromaDB
RAG --> Ollama
Classifier --> Ollama
Tools --> Ollama
```
## Enrutamiento
```mermaid
flowchart TD
A[Mensaje] --> B[Categoría e intención]
B --> C{Normativa y cálculo}
C -->|Ambos| D[RAG y herramientas]
C -->|Normativa| E[RAG]
C -->|Cálculo| F[Herramientas]
C -->|Ninguno| G[Orientación]
D --> H[Registro JSONL]
E --> H
F --> H
G --> H
```
## Consulta documental
```mermaid
sequenceDiagram
participant A as Alumno
participant C as CLI
participant R as RAG
participant V as ChromaDB
participant O as Ollama
A->>C: Pregunta
C->>R: Consulta contextual
R->>O: Embedding
R->>V: Buscar y filtrar
V-->>R: Fragmentos
R->>O: Generar con evidencia
R-->>C: Validar citas o abstenerse
C-->>A: Respuesta
```
## Cálculo
```mermaid
sequenceDiagram
participant A as Alumno
participant C as CLI
participant O as Ollama
participant T as Herramienta
A->>C: Cálculo
C->>O: Mensaje y tools
loop Hasta ocho rondas
O-->>C: Tool call
C->>T: Validar y ejecutar
T-->>C: Resultado
C->>O: Mensaje tool
end
O-->>C: Respuesta final
C-->>A: Respuesta y registro
```
