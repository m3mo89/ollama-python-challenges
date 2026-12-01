import argparse,time
from core.common import MODELS,msg,chat,save
from core.conversation import Conversation
from core.classifier import classify,intent,route
from core.tools import agent
from core.rag import RAG,ABSTAIN
class Assistant:
    def __init__(self,model): self.conversation=Conversation(model); self.rag=None
    def ask(self,q):
        c=self.conversation; m=c.model; start=time.perf_counter(); category=None; path=None; sources=[]; trace=[]; error=None
        try:
            context='\n'.join(x['role']+': '+x['content'] for x in c.history[-10:])+ '\nPregunta actual: '+q
            category=classify(m,context); i=intent(m,context); path=route(category,i.herramienta,i.normativa)
            if path in ('rag','mixta'):
                if self.rag is None: self.rag=RAG()
                a,sources=self.rag.answer(m,context)
                if path=='mixta' and sources:
                    b,trace=agent(m,[msg('Usa herramientas para operar solo con datos explícitos del texto respaldado. No inventes reglas.','system'),msg(q+'\nEvidencia:\n'+a)])
                    a+='\nCálculo: '+b
            elif path=='tools': a,trace=agent(m,c.history+[msg(q)])
            else: a=chat(m,context,'Ofrece orientación general, no inventes normas ni datos institucionales.').message.content
        except Exception as e: error=str(e); a='No pude completar la solicitud: '+error
        c.add(q,a)
        record=dict(modelo=m,categoria=category,ruta=path,pregunta=q,respuesta=a,tiempo=time.perf_counter()-start,fuentes=sources,herramientas=trace,error=error)
        save('reto12',[record],'interacciones.jsonl'); return record

def main():
    p=argparse.ArgumentParser(); p.add_argument('--modelo',choices=MODELS,default=MODELS[0]); args=p.parse_args(); app=Assistant(args.modelo)
    while True:
        try: q=input('Alumno: ')
        except (EOFError,KeyboardInterrupt): break
        if q=='/salir': break
        cmd=app.conversation.command(q)
        if cmd is not None: print(cmd); continue
        print(app.ask(q)['respuesta'])
if __name__=='__main__': main()
