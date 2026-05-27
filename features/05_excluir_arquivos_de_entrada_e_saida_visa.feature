Feature: Excluir arquivos criados
  Como usuario, eu quero excluir os arquivos criados na conversao dos arquivos de entrada e saida Argentina para novas conversoes

  Scenario: Excluir arquivos criados para o teste
    Given que tenho os arquivos de entrada e saida Visa Argentina com extensao csv criados
    When excluo estes arquivos
    Then valido que os arquivos foram excluidos