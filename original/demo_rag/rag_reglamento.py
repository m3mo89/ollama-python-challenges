"""
RAG local para consultar el reglamento de estudios con Ollama (llama3.2:3b).

Requisitos (una sola vez):
    ollama pull llama3.2:3b
    ollama pull nomic-embed-text
    pip install ollama chromadb pypdf

Uso:
    python rag_reglamento.py indexar ./pdfs        # lee todos los PDF de la carpeta
    python rag_reglamento.py preguntar "¿Cuántas faltas se permiten por asignatura?"
    python rag_reglamento.py chat                  # modo conversación (salir con Enter vacío)
"""
import pathlib
import re
import sys

import chromadb
import ollama
from pypdf import PdfReader

LLM = "llama3.2:3b"
EMB = "nomic-embed-text"
K = 5  # fragmentos que se recuperan por pregunta

db = chromadb.PersistentClient(path="./indice_reglamento")
col = db.get_or_create_collection("reglamento", metadata={"hnsw:space": "cosine"})

PATRON_ART = re.compile(r"\bArt[íi]culo\s+(\d+\s*(?:bis|ter)?)", re.IGNORECASE)

SISTEMA = """Eres un asistente que responde preguntas sobre el reglamento de estudios de la institución.
Reglas:
1. Usa SOLO la información de los fragmentos proporcionados. No inventes.
2. Si la respuesta no está en los fragmentos, responde: "No encontré esa información en el reglamento."
3. Cita siempre la fuente entre corchetes con archivo, artículo y página, por ejemplo [Reglamento.pdf, Art. 25, p. 12].
4. Responde en español, de forma breve y clara."""


def fragmentar(texto, tam=1000, solape=150):
    """Corta el texto en trozos de ~tam caracteres con solapamiento."""
    texto = re.sub(r"[ \t]+", " ", texto)
    trozos, i = [], 0
    while i < len(texto):
        trozos.append(texto[i:i + tam])
        i += tam - solape
    return trozos


def indexar(carpeta):
    pdfs = sorted(pathlib.Path(carpeta).glob("**/*.pdf"))
    if not pdfs:
        sys.exit(f"No hay PDF en {carpeta}")
    for pdf in pdfs:
        print(f"Indexando {pdf.name} ...")
        ultimo_art = ""  # el artículo "vigente" pasa de una página a la siguiente
        for n, pagina in enumerate(PdfReader(pdf).pages, start=1):
            texto = (pagina.extract_text() or "").strip()
            if len(texto) < 50:
                print(f"  ! p. {n}: casi sin texto (¿PDF escaneado? aplica OCR primero)")
                continue
            trozos, metas = fragmentar(texto), []
            for t in trozos:
                encontrados = list(dict.fromkeys(m.strip() for m in PATRON_ART.findall(t)))
                arts = ", ".join(encontrados) if encontrados else ultimo_art
                if encontrados:
                    ultimo_art = encontrados[-1]
                metas.append({"archivo": pdf.name, "pagina": n, "articulos": arts})
            embs = ollama.embed(model=EMB, input=["search_document: " + t for t in trozos])["embeddings"]
            ids = [f"{pdf.name}-p{n}-{i}" for i in range(len(trozos))]
            col.upsert(ids=ids, documents=trozos, embeddings=embs, metadatas=metas)
    print(f"Listo. Fragmentos en el índice: {col.count()}")


def preguntar(pregunta):
    q = ollama.embed(model=EMB, input="search_query: " + pregunta)["embeddings"][0]
    r = col.query(query_embeddings=[q], n_results=K)
    docs, metas = r["documents"][0], r["metadatas"][0]
    if not docs:
        print("El índice está vacío. Ejecuta primero: python rag_reglamento.py indexar ./pdfs")
        return
    contexto = "\n\n".join(
        f"[{m['archivo']}, Art. {m['articulos'] or 's/n'}, p. {m['pagina']}]\n{d}"
        for d, m in zip(docs, metas)
    )
    resp = ollama.chat(
        model=LLM,
        messages=[
            {"role": "system", "content": SISTEMA},
            {"role": "user", "content": f"Fragmentos del reglamento:\n{contexto}\n\nPregunta: {pregunta}"},
        ],
        options={"temperature": 0.1, "num_ctx": 8192},  # contexto amplio para que quepan los fragmentos
    )
    print("\n" + resp["message"]["content"])
    print("\nFragmentos consultados:")
    for m in metas:
        print(f"  - {m['archivo']}  p. {m['pagina']}  Art. {m['articulos'] or 's/n'}")


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "indexar":
        indexar(sys.argv[2])
    elif len(sys.argv) >= 3 and sys.argv[1] == "preguntar":
        preguntar(" ".join(sys.argv[2:]))
    elif len(sys.argv) == 2 and sys.argv[1] == "chat":
        while (p := input("\nPregunta> ").strip()):
            preguntar(p)
    else:
        print(__doc__)
