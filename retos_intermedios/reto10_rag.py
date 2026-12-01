import argparse
from core.common import MODELS
from core.challenges import r10
from core.rag import RAG

def main():
    p=argparse.ArgumentParser(description='RAG del reglamento: extensión del código original')
    p.add_argument('accion',nargs='?',choices=['evaluar','indexar','preguntar','chat'],default='evaluar')
    p.add_argument('pregunta',nargs='?')
    p.add_argument('--modelo',choices=MODELS,default=MODELS[0])
    p.add_argument('--umbral',type=float,default=None)
    args=p.parse_args()
    if args.umbral is not None:
        import os
        os.environ['RAG_DISTANCE']=str(args.umbral)
    if args.accion=='evaluar': return r10()
    rag=RAG()
    if args.accion=='indexar': print('Fragmentos:',rag.col.count())
    elif args.accion=='preguntar':
        if not args.pregunta: p.error('Indica una pregunta')
        print(rag.answer(args.modelo,args.pregunta)[0])
    else:
        while (q:=input('Pregunta> ').strip()): print(rag.answer(args.modelo,q)[0])

if __name__=='__main__': main()
