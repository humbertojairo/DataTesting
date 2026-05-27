Feature: Criar aquivos de entrada e saida Visa Argentina em formato csv
  Como usuario, eu quero criar um arquivo de entrada e um arquivo de saida no formato csv com os respectivos arquivos de entrada e saida em formato txt

  Scenario: Criar aquivos de entrada e saida Visa Argentina
    Given que tenho arquivos com transacao correspondente de entrada e saida Visa Argentina
    When converto criando arquivos com extensao csv para cada um com campos necessarios
    Then valido que os arquivos foram criados com os respectivos registros