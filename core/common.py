import csv, json, os, time, uuid
from pathlib import Path
from datetime import datetime, timezone
ROOT = Path(__file__).resolve().parents[1]
MODELS = os.getenv('MODELOS','llama3.2,qwen2.5:3b').split(',')
EMBED = 'nomic-embed-text'
RUN = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S')+'-'+uuid.uuid4().hex[:8]
def client():
    from ollama import Client
    return Client(host='http://127.0.0.1:11434', timeout=180)
def msg(content, role='user'): return {'role':role,'content':content}
def chat(model, prompt, system=None, **kw):
    messages=([msg(system,'system')] if system else [])+[msg(prompt)]
    return client().chat(model=model,messages=messages,**kw)
def structured(model, prompt, schema, system=None):
    r=chat(model,prompt,system,format=schema.model_json_schema(),options={'temperature':0})
    return schema.model_validate_json(r.message.content)
def timed(fn):
    t=time.perf_counter(); value=fn(); return value,time.perf_counter()-t
def save(ret, rows, name='datos.jsonl'):
    p=ROOT/'resultados'/ret/RUN/name; p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('a',encoding='utf8') as f:
        for row in rows: f.write(json.dumps(row,ensure_ascii=False,default=str)+'\n')
    print('Resultado:',p); return p
def csv_save(ret, rows, name):
    p=ROOT/'resultados'/ret/RUN/name; p.parent.mkdir(parents=True,exist_ok=True)
    if rows:
        with p.open('w',encoding='utf8',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print('Resultado:',p); return p
def attempt(fn):
    try: return fn(),None
    except Exception as e: return None,f'{type(e).__name__}: {e}'
def summary(values):
    import statistics as s
    return dict(n=len(values),media=s.mean(values),mediana=s.median(values),de=s.stdev(values) if len(values)>1 else None,min=min(values),max=max(values)) if values else {'n':0}
