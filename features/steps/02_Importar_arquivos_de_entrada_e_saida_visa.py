from behave import given, when, then
from convert.registros import validarexistenciaarquivo, criararquivoscsventrada, criararquivoscsvsaida

@given("que tenho arquivos com transacao correspondente de entrada e saida Visa Argentina")
def validar_existencia_arquivos_transacao_visa_entrada_saida(context):
    context.dataentrada = validarexistenciaarquivo("PTLF.ixb24e.VISA").existe
    context.datasaida = validarexistenciaarquivo("Outgoing_Visa_ixvo_000004.Visa").existe

@when("converto criando arquivos com extensao csv para cada um com campos necessarios")
def criar_arquivos_csv(context):
    criararquivoscsventrada("PTLF.ixb24e.VISA", "sim")
    criararquivoscsvsaida("Outgoing_Visa_ixvo_000004.Visa", "sim")

@then("valido que os arquivos foram criados com os respectivos registros")
def validar_arquivos_csv_criados(context):
    context.existe = validarexistenciaarquivo("dadosPtlf.csv").existe
    assert context.existe == True
    context.existe = validarexistenciaarquivo("dadosOutgoing.csv").existe
    assert context.existe == True