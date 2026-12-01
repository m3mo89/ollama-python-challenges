import json
from pathlib import Path
from core.rag import fragmentar, filtrar, validar_citas, RAG, ABSTAIN
from core.schemas import Cita
from pypdf import PdfReader

def test_fragmentar():
    assert fragmentar('abcdefghij',5,2)==['abcde','defgh','ghij','j']

def test_filter():
    items=[{'distance':0.2},{'distance':0.8}]
    assert filtrar(items,.45)==items[:1]
    assert filtrar(items,None)==items

def test_citations():
    sources=[dict(id='a',text='texto real',metadata={'archivo':'a.pdf','pagina':1,'articulos':'1'},distance=.1)]
    assert validar_citas([Cita(fuente='a',extracto='texto')],sources)
    assert not validar_citas([Cita(fuente='b',extracto='texto')],sources)
    assert not validar_citas([Cita(fuente='a',extracto='inventado')],sources)

def test_abstain_without_model(monkeypatch):
    r=RAG.__new__(RAG)
    monkeypatch.setattr(r,'retrieve',lambda *args:[])
    assert r.answer('modelo','pregunta')==(ABSTAIN,[])

def test_reference_pages():
    root=Path(__file__).resolve().parents[1]
    cases=json.loads((root/'data/test_cases/reglamento.json').read_text())
    assert len(cases)==15
    for c in cases[:12]:
        for f in c['fuente']:
            page=PdfReader(root/'data/reglamento'/f['archivo']).pages[f['pagina']-1]
            assert page.extract_text().strip()
