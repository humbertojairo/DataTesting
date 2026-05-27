from behave import given, when, then
from convert.registros import validarexistenciaarquivo, comparararquivostransacoes

@given("que tenho arquivos texto com transacoes de entrada e saida Visa Argentina")
def validar_existencia_arquivos_transacao_visa_entrada_saida(context):
    context.dataentrada = validarexistenciaarquivo("PTLF.ixb24e.VISA").existe
    context.datasaida = validarexistenciaarquivo("Outgoing_Visa_ixvo_000004.Visa").existe

@when("comparo as transacoes entre os dois arquivos identificando as transacoes encontradas e nao encontradas")
def comparar_arquivos_transacoes(context):
    comparararquivostransacoes("PTLF.ixb24e.VISA", "Outgoing_Visa_ixvo_000004.Visa")

@then("crio arquivo comparar.txt com o resultado")
def criar_arquivo_comparartxt(context):
    context.existe = validarexistenciaarquivo("comparar.txt").existe
    assert context.existe == True