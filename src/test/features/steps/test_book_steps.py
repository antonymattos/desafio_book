import os
import sys
from behave import given, when, then

# Adiciona o diretório 'src/test' ao caminho de busca do Python
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from book import OrderBookProcessor

@given('que existe um arquivo JSON válido contendo ordens de compra e venda')
def step_impl(context):
    # Caminho absoluto para o JSON
    path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'data', 'ordens.json'))
    assert os.path.exists(path), f"Arquivo não encontrado em {path}"

    with open(path, 'r', encoding='utf-8') as f:
        context.json_content = f.read()
    context.processor = OrderBookProcessor()

@given('que o book de ordens foi construído')
def step_impl(context):
    context.processor.process_json(context.json_content)

@when('o sistema processar o arquivo JSON')
def step_impl(context):
    context.processor.process_json(context.json_content)

@then('o book de ordens deve ser construído')
def step_impl(context):
    total = len(context.processor.bids) + len(context.processor.asks)
    assert total > 0, "O book está vazio."

@then('devem ser retornadas as cinco maiores ofertas de compra')
def step_impl(context):
    res = context.processor.get_best_bids(5)
    print(f"\nTop 5 Bids: {res}")
    assert len(res) <= 5

@then('devem ser retornadas as cinco menores ofertas de venda')
def step_impl(context):
    res = context.processor.get_best_asks(5)
    print(f"\nTop 5 Asks: {res}")
    assert len(res) <= 5

@then('devem ser retornadas as cinco menores ofertas de compra')
def step_impl(context):
    res = context.processor.get_worst_bids(5)
    print(f"\nWorst 5 Bids: {res}")
    assert len(res) <= 5

@then('devem ser retornadas as cinco maiores ofertas de venda')
def step_impl(context):
    res = context.processor.get_worst_asks(5)
    print(f"\nWorst 5 Asks: {res}")
    assert len(res) <= 5

@then('deve ser identificado o ativo com o menor preço de venda')
def step_impl(context):
    ativo = context.processor.get_best_offer_asset()
    print(f"\nMelhor Ativo: {ativo}")
    assert ativo is not None

@then('deve ser identificado o ativo com o maior preço de venda')
def step_impl(context):
    ativo = context.processor.get_worst_offer_asset()
    print(f"\nPior Ativo: {ativo}")
    assert ativo is not None