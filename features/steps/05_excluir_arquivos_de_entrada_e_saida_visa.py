from behave import given, when, then
from convert.registros import excluiarquivos, validarexistenciaarquivo

@given("que tenho os arquivos de entrada e saida Visa Argentina com extensao csv criados")
def validar_arquivos_existentes(context):
    context.dataentrada = validarexistenciaarquivo("dadosPtlf.csv").existe
    context.datasaida = validarexistenciaarquivo("dadosOutgoing.csv").existe

@when("excluo estes arquivos")
def excluir_arquivos(context):
    excluiarquivos()

@then("valido que os arquivos foram excluidos")
def validar_arquivos_csv_excluidos(context):
    context.existe = validarexistenciaarquivo("dadosPtlf.csv").existe
    assert context.existe == False
    context.datasaida = validarexistenciaarquivo("dadosOutgoing.csv").existe
    assert context.existe == False