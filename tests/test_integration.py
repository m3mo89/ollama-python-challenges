import os
import pytest
from core.common import MODELS, chat, structured
from core.classifier import classify
from core.schemas import Categoria

pytestmark = pytest.mark.skipif(os.getenv('TEST_OLLAMA') != '1', reason='Requiere Ollama local')

@pytest.mark.parametrize('model', MODELS)
def test_connection(model):
    assert chat(model, 'Hola').message.content

@pytest.mark.parametrize('model', MODELS)
def test_structured_output(model):
    result = structured(model, 'Devuelve una categoría válida.', Categoria,
                        'Devuelve un objeto JSON conforme al esquema.')
    assert isinstance(result, Categoria)

@pytest.mark.parametrize('model', MODELS)
def test_local(model):
    text = 'Solicito constancia'
    actual = classify(model, text)
    assert actual == 'tramite', f'{model}: esperado tramite, obtenido {actual!r}'
