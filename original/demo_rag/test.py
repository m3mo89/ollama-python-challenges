# Requiere: pip install ollama   (y el servidor de Ollama en ejecución)
from ollama import chat

respuesta = chat(
    model="llama3.2:3b",
    messages=[
        {"role": "system", "content": "Responde en español y en máximo tres oraciones."},
        {"role": "user", "content": "¿Qué es un modelo de pesos abiertos?"},
    ],
    options={"temperature": 0.3, "num_ctx": 8192},
    keep_alive="10m",
)
print(respuesta.message.content)

# Métricas: tokens generados y velocidad
tps = respuesta.eval_count / (respuesta.eval_duration / 1e9)
print(f"{respuesta.eval_count} tokens a {tps:.1f} tokens/s")
