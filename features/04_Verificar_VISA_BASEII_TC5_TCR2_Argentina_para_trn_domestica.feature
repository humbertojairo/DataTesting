Feature: Verificar VISA BASEII TC5 TCR2 Argentina no campo trn domestica na posicao 17a19 igual "AR^"
  Como usuario, eu quero verificar o registro VISA BASEII TC5 TCR2 Argentina para validar o campo trn domestica com conteudo igual "AR^"

  Scenario: Validar no arquivo VISA BASEII o registro TC5 TCR2 pos=17a19
    Given que tenho o arquivo de saida visa baseii em csv
    When valido em todas as transacoes tc5tcr2 o conteudo do campo trn domestica na posicao 17a19 igual a AR^
    Then crio arquivo tc5tcr2pos17a19.txt com o resultado
    