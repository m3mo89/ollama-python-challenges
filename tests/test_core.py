import pytest
from datetime import date
from core.tools import calcular,diferencia
from core.conversation import Conversation
from core.classifier import route
from core.schemas import Alumno,Juicio
from core.embeddings import cosine
from core.common import save

def test_math(): assert calcular('(17*23)+1')=='392'
@pytest.mark.parametrize('x',['__import__("os")','2**100','[1,2]','1/0'])
def test_bad(x):
    with pytest.raises(Exception): calcular(x)
def test_dates(): assert diferencia('2026-12-15',date(2026,11,30))==15
def test_history():
    c=Conversation(limit=2); c.add('a','b'); c.add('c','d'); assert len(c.history)==2; c.command('/reset'); assert not c.history
def test_route(): assert route('tramite',True,False)=='mixta' and route('otro',True,False)=='tools'
def test_schema():
    with pytest.raises(ValueError): Juicio(puntaje=6,razon='x')
def test_cosine(): assert cosine([1,0],[1,0])==1 and cosine([1,0],[0,1])==0
