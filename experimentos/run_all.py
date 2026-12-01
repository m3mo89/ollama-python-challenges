from core import challenges as c
from core.common import save
if __name__=='__main__':
    for i in [1,2,3,4,6,7,8,9,10,11]:
        try: getattr(c,f'r{i}')()
        except Exception as e: save('ejecucion',[{'reto':i,'error':str(e)}])
