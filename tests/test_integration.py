import os,pytest
from core.common import MODELS,chat,structured
from core.schemas import Categoria
@pytest.mark.skipif(os.getenv('TEST_OLLAMA')!='1',reason='Requiere Ollama local')
@pytest.mark.parametrize('model',MODELS)
def test_local(model):
    assert chat(model,'Hola').message.content
    assert structured(model,'Solicito constancia',Categoria,'Clasifica como trámite, duda académica, queja u otro.').categoria=='tramite'
