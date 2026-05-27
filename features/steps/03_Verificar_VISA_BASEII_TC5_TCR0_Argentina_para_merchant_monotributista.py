from behave import given, when, then
from convert.registros import validarexistenciaarquivo, validartc5tcr0pos168conteudoigualaD

@given("que tenho o arquivo de saida visa baseii em csv")
def validar_arquivos_csv_criados(context):
    context.existe = validarexistenciaarquivo("dadosOutgoing.csv").existe

@when("valido em todas as transacoes tc5tcr0 o conteudo do campo merchant monotributista na posicao 168 igual a D")
def ler_transacoes_tc5tcr0_pos168(context):
    validartc5tcr0pos168conteudoigualaD(context)

@then("crio arquivo tc5tcr0pos168.txt com o resultado")
def criar_arquivo_tc5tcr0pos168txt(context):
    context.existe = validarexistenciaarquivo("tc5tcr0pos168.txt").existe
    assert context.existe == True