from core import classifier
from core.schemas import Categoria
import pytest

@pytest.mark.parametrize('label', ['tramite', 'duda_academica', 'queja', 'otro'])
def test_classifier_returns_model_label(monkeypatch, label):
    def fake(model, prompt, schema, system):
        assert model == 'test-model'
        assert prompt == 'mensaje de prueba'
        assert schema is Categoria
        assert all(x in system for x in ('tramite', 'duda_academica', 'queja', 'otro'))
        return Categoria(categoria=label)
    monkeypatch.setattr(classifier, 'structured', fake)
    assert classifier.classify('test-model', 'mensaje de prueba') == label

def test_few_shot_is_optional(monkeypatch):
    prompts = []
    def fake(model, prompt, schema, system):
        prompts.append(system)
        return Categoria(categoria='otro')
    monkeypatch.setattr(classifier, 'structured', fake)
    classifier.classify('m', 'q')
    classifier.classify('m', 'q', 'EJEMPLO_INDEPENDIENTE')
    assert 'EJEMPLO_INDEPENDIENTE' not in prompts[0]
    assert 'EJEMPLO_INDEPENDIENTE' in prompts[1]
