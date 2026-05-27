from behave import given, when, then
from convert.registros import validarexistenciaarquivo, validartc5tcr2pos17a19conteudoigualaAR

@given("Given que tenho o arquivo de saida visa baseii em csv")
def validar_arquivos_csv_criados(context):
    context.existe = validarexistenciaarquivo("dadosOutgoing.csv").existe

@when("valido em todas as transacoes tc5tcr2 o conteudo do campo trn domestica na posicao 17a19 igual a AR^")
def ler_transacoes_tc5tcr2_pos17a19(context):
    validartc5tcr2pos17a19conteudoigualaAR(context)

@then("crio arquivo tc5tcr2pos17a19.txt com o resultado")
def criar_arquivo_tc5tcr2pos17a19txt(context):
    context.existe = validarexistenciaarquivo("tc5tcr2pos17a19.txt").existe
    assert context.existe == True
    