import numpy as np
from core.common import client,EMBED
def embed(texts): return client().embed(model=EMBED,input=texts).embeddings
def cosine(a,b):
    a,b=np.asarray(a),np.asarray(b); d=np.linalg.norm(a)*np.linalg.norm(b)
    if not d: raise ValueError('Vector nulo')
    return float(np.dot(a,b)/d)
def search(frases,query,prefix=False):
    vectors=embed([('search_document: ' if prefix else '')+x for x in frases]); q=embed([('search_query: ' if prefix else '')+query])[0]
    return sorted([(f,cosine(v,q)) for f,v in zip(frases,vectors)],key=lambda x:-x[1])[:3]
