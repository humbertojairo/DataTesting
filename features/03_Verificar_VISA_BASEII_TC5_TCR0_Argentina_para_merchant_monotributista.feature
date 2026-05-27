Feature: Verificar VISA BASEII TC5 TCR0 Argentina para merchant monotributista na posicao 168 igual "D"
  Como usuario, eu quero verificar o registro VISA BASEII TC5 TCR0 Argentina para validar o campo merchant monotributista com conteudo igual "D"

  Scenario: Validar no arquivo VISA BASEII o registro TC5 TCR0 pos=168
    Given que tenho o arquivo de saida visa baseii em csv
    When valido em todas as transacoes tc5tcr0 o conteudo do campo merchant monotributista na posicao 168 igual a D
    Then crio arquivo tc5tcr0pos168.txt com o resultado