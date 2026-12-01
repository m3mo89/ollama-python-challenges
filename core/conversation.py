from core.common import MODELS,msg,client,save
class Conversation:
    def __init__(self,model=MODELS[0],limit=None): self.model=model; self.limit=limit; self.history=[]
    def add(self,q,a):
        self.history.extend([msg(q),msg(a,'assistant')]); self.history=self.history[-self.limit:] if self.limit else self.history
    def command(self,q):
        if q=='/reset': self.history.clear(); return 'Historial borrado'
        if q.startswith('/modelo '):
            m=q.split(maxsplit=1)[1]
            if m not in MODELS: return 'Modelo no configurado'
            self.model=m; return 'Modelo: '+m
        return None
    def ask(self,q):
        r=client().chat(model=self.model,messages=self.history+[msg(q)]); a=r.message.content; self.add(q,a); return a

def cli():
    c=Conversation()
    while True:
        q=input('Tú: ')
        if q=='/salir': break
        cmd=c.command(q)
        if cmd is not None: print(cmd); save('reto05',[{'command':q,'model':c.model,'history':c.history}]); continue
        try:
            a=c.ask(q); print(a); save('reto05',[{'model':c.model,'question':q,'answer':a}])
        except Exception as e: print('Error:',e)
