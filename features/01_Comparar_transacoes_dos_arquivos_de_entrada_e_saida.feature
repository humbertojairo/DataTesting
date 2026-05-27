Feature: Comparar transacoes nos aquivos de entrada e saida Visa Argentina criando arquivo texto com encontradas e nao encontradas
  Como usuario, eu quero comparar as transacoes nos arquivos de entrada e saida Visa Argentina para identificar as transacoes encontradas e nao encontradas

  Scenario: Criar um aquivo texto relacionando as transacoes encontradas e nao encontradas nos arquivos de entrada e saida Visa Argentina
    Given que tenho arquivos texto com transacoes de entrada e saida Visa Argentina
    When comparo as transacoes entre os dois arquivos identificando as transacoes encontradas e nao encontradas
    Then crio arquivo comparar.txt com o resultado