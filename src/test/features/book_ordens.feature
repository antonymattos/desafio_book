Feature: Processamento do Book de Ordens

  Background:
    Given que existe um arquivo JSON válido contendo ordens de compra e venda

  Scenario: Construir o Book de Ordens
    When o sistema processar o arquivo JSON
    Then o book de ordens deve ser construído

  Scenario: Identificar as cinco melhores ofertas de compra
    Given que o book de ordens foi construído
    Then devem ser retornadas as cinco maiores ofertas de compra

  Scenario: Identificar as cinco melhores ofertas de venda
    Given que o book de ordens foi construído
    Then devem ser retornadas as cinco menores ofertas de venda

  Scenario: Identificar as cinco piores ofertas de compra
    Given que o book de ordens foi construído
    Then devem ser retornadas as cinco menores ofertas de compra

  Scenario: Identificar as cinco piores ofertas de venda
    Given que o book de ordens foi construído
    Then devem ser retornadas as cinco maiores ofertas de venda

  Scenario: Identificar o ativo com a melhor oferta
    Given que o book de ordens foi construído
    Then deve ser identificado o ativo com o menor preço de venda

  Scenario: Identificar o ativo com a pior oferta
    Given que o book de ordens foi construído
    Then deve ser identificado o ativo com o maior preço de venda