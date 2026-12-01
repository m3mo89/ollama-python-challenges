import csv,json
from collections import defaultdict
from core.common import ROOT,summary,save
if __name__=='__main__':
    results=[]
    for p in sorted((ROOT/'resultados').glob('reto*/*/*')):
        if p.suffix not in ('.csv','.jsonl'): continue
        rows=list(csv.DictReader(p.open())) if p.suffix=='.csv' else [json.loads(x) for x in p.read_text().splitlines() if x.strip()]
        groups=defaultdict(list)
        for r in rows: groups[(r.get('modelo',r.get('generador','')),r.get('juez',''),r.get('modo',''),str(r.get('temperatura','')),r.get('condicion',''),r.get('esquema',''))].append(r)
        for group,items in groups.items():
            stats={}
            for k in ['segundos','tiempo','tokens_s','ttft','puntaje','exactitud_campos','correcta','validacion','exactitud']:
                vals=[]
                for r in items:
                    try:
                        v=r.get(k); vals.append(float(v) if str(v).lower() not in ('true','false') else float(str(v).lower()=='true'))
                    except (ValueError,TypeError): pass
                if vals: stats[k]=summary(vals)
            results.append(dict(archivo=str(p.relative_to(ROOT)),grupo=group,n=len(items),errores=sum(bool(r.get('error')) for r in items),estadisticas=stats))
    save('comparativos',results,'resumen.jsonl')
