import csv
import os

class validarexistenciaarquivo():
    def __init__(self, nome):
        if os.path.exists(nome):
            self.existe = True 
        else:
            self.existe = False

class comparararquivostransacoes():
    def __init__(self, dataentrada, datasaida):

        # dicionário
        data_list_entrada = criararquivoscsventrada(dataentrada,"nao").data_list

        # dicionário
        data_list_saida = criararquivoscsvsaida(datasaida,"nao").data_list

        encontradoentrada = ""
        naoencontradoentrada = ""
        #transactioncode_saida = ""
        for i, line_entrada in enumerate(data_list_entrada):
            rretailerid_entrada = line_entrada['PTXAARRETAILERID']
            trandat_entrada = line_entrada['PTXAATRANDAT']
            amt1_entrada = line_entrada['PTXAAAMT1']
            apprvcde_entrada = line_entrada['PTXAAAPPRVCDE']

            contador = 0
            for j, line_saida in enumerate(data_list_saida):
                transactioncode_saida = line_saida['TRANSACTIONCODE']
                trandat_saida = line_saida['PTXAATRANDAT']
                amt1_saida = line_saida['PTXAAAMT1']
                apprvcde_saida = line_saida['PTXAAAPPRVCDE']
                rretailerid_saida = line_saida['PTXAARRETAILERID']
                if rretailerid_entrada == rretailerid_saida and \
                    trandat_entrada == trandat_saida and \
                    amt1_entrada == amt1_saida and \
                    apprvcde_entrada == apprvcde_saida:
                    contador += 1
            
            if contador == 1:
                encontradoentrada += rretailerid_entrada+","+trandat_entrada+","+amt1_entrada+","+apprvcde_entrada+" -> Encontrada " + str(contador) + " vez\n"
            elif contador > 1:
                encontradoentrada += rretailerid_entrada+","+trandat_entrada+","+amt1_entrada+","+apprvcde_entrada+" -> Encontrada " + str(contador) + " vezes\n"
            else:
                naoencontradoentrada += rretailerid_entrada+","+trandat_entrada+","+amt1_entrada+","+apprvcde_entrada+" -> Nao encontrada\n"

        encontradosaida = ""
        naoencontradosaida = ""
        for k, line_saida in enumerate(data_list_saida):
            transactioncode_saida = line_saida['TRANSACTIONCODE']
            rretailerid_saida = line_saida['PTXAARRETAILERID']
            trandat_saida = line_saida['PTXAATRANDAT']
            amt1_saida = line_saida['PTXAAAMT1']
            apprvcde_saida = line_saida['PTXAAAPPRVCDE']

            contador = 0
            for l, line_entrada in enumerate(data_list_entrada):
                rretailerid_entrada = line_entrada['PTXAARRETAILERID']
                trandat_entrada = line_entrada['PTXAATRANDAT']
                amt1_entrada = line_entrada['PTXAAAMT1']
                apprvcde_entrada = line_entrada['PTXAAAPPRVCDE']

                if rretailerid_entrada == rretailerid_saida and \
                    trandat_entrada == trandat_saida and \
                    amt1_entrada == amt1_saida and \
                    apprvcde_entrada == apprvcde_saida:
                    contador += 1
            
            if contador == 1:
                encontradosaida += transactioncode_saida+","+rretailerid_saida+","+trandat_saida+","+amt1_saida+","+apprvcde_saida+" -> Encontrada " + str(contador) + " vez \n"
            elif contador > 1:
                encontradosaida += transactioncode_saida+","+rretailerid_saida+","+trandat_saida+","+amt1_saida+","+apprvcde_saida+" -> Encontrada " + str(contador) + " vezes \n"
            else:
                naoencontradosaida += transactioncode_saida+","+rretailerid_saida+","+trandat_saida+","+amt1_saida+","+apprvcde_saida+" -> Nao encontrada\n"

        # Salvando o resultado
        with open("comparar.txt", "w") as file:
            file.write("Transacoes do arquivo de entrada encontradas no arquivo de saida\n")
            file.write("PTXAARRETAILERID,PTXAATRANDAT,PTXAAAMT1,PTXAAAPPRVCDE\n")
            file.write(encontradoentrada)
            file.write("\n")

            file.write("Transacoes do arquivo de entrada nao encontradas no arquivo de saida\n")
            file.write("PTXAARRETAILERID,PTXAATRANDAT,PTXAAAMT1,PTXAAAPPRVCDE\n")
            file.write(naoencontradoentrada)
            file.write("\n")

            file.write("Transacoes do arquivo de saida encontradas no arquivo de entrada\n")
            file.write("TRANSACTIONCODE,PTXAARRETAILERID,PTXAATRANDAT,PTXAAAMT1,PTXAAAPPRVCDE\n")
            file.write(encontradosaida)
            file.write("\n")

            file.write("Transacoes do arquivo de saida nao encontradas no arquivo de entrada\n")
            file.write("TRANSACTIONCODE,PTXAARRETAILERID,PTXAATRANDAT,PTXAAAMT1,PTXAAAPPRVCDE\n")
            file.write(naoencontradosaida)

class criararquivoscsventrada():
    def __init__(self, dataentrada, criaarquivocsv):

        lines = lerarquivotxt(dataentrada).conteudoarquivo.strip().split("\n")

        # dicionários
        data_list = []
        entry = {}

        for line in lines:
            if line.strip()[0:4].strip() != "0000":
                entry = {
                    "PTXAARRETAILERID": line[165:184].strip(),
                    "PTXAATRANDAT": line[260:264].strip(),
                    "PTXAAAMT1": line[474:482].strip(),
                    "PTXAAAPPRVCDE": line[616:622].strip()
                }

                data_list.append(entry)

        if criaarquivocsv == "sim":
            csv_file = "dadosPtlf.csv"

            with open(csv_file, mode='w', newline='', encoding='utf-8') as file:
                writer = csv.DictWriter(file, fieldnames=data_list[0].keys())
                writer.writeheader()
                writer.writerows(data_list)
        elif criaarquivocsv == "nao":
            self.data_list = data_list

class criararquivoscsvsaida():
    def __init__(self, datasaida, criaarquivocsv):

        lines = lerarquivotxt(datasaida).conteudoarquivo.strip().split("\n")

        # dicionários
        data_list = []
        entry = {}

        transactioncode = ""
        trandat = ""
        amt1 = ""
        apprvcde = ""
        reimbursementattribute = ""
        rretailerid = ""
        countrycode = ""

        for line in lines:
            if line.strip()[2:4].strip() == "00" and line.strip()[0:1].strip() != "9":
                transactioncode = line[0:4].strip()
                trandat = line[57:61].strip()
                amt1 = line[80:88].strip()
                apprvcde = line[151:157].strip()
                reimbursementattribute = line[167:168].strip()
                entry = {
                    "TRANSACTIONCODE": transactioncode, ##500
                    "PTXAATRANDAT": trandat, ##500
                    "PTXAAAMT1": amt1, ##500
                    "PTXAAAPPRVCDE": apprvcde, ##500
                    "PTXAAREIMBURSEMENTATTRIBUTE": reimbursementattribute ##500
                }
            elif line.strip()[2:4].strip() == "01":
                rretailerid = line[80:95].strip()
                entry["PTXAARRETAILERID"] = rretailerid ##501
            elif line.strip()[2:4].strip() == "02":
                countrycode = line[16:19].strip()
                entry["PTXAACOUNTRYCODE"] = countrycode ##502
                data_list.append(entry)

        if criaarquivocsv == "sim":
            csv_file = "dadosOutgoing.csv"

            with open(csv_file, mode='w', newline='', encoding='utf-8') as file:
                writer = csv.DictWriter(file, fieldnames=data_list[0].keys())
                writer.writeheader()
                writer.writerows(data_list)
        elif criaarquivocsv == "nao":
            self.data_list = data_list

class lerarquivotxt():
    def __init__(self, arquivo):
        # ler registros do arquivo txt
        with open(arquivo, "r") as data:
            self.conteudoarquivo = data.read()

class lerarquivocsv():
    def __init__(self, arquivo):
        # ler registros do arquivo csv
        with open(arquivo, "r") as data:
            self.conteudoarquivo = csv.reader(data, delimiter=",")

class excluiarquivos():
    def __init__(self):
        #pasta = "diretorio"
        diretorio = os.listdir()
        if "dadosPtlf.csv" in diretorio:
            os.remove('{}/{}'.format(".", "dadosPtlf.csv"))
        if "dadosOutgoing.csv" in diretorio:
            os.remove('{}/{}'.format(".", "dadosOutgoing.csv"))

class lerregistrostc5tcr0pos168():
    def __init__(self):
        # ler registros do arquivo dadosOutgoing.csv onde contem os dados do arquivo de entrada e saida relacionados
        with open("dadosOutgoing.csv", "r") as data:
            data_list = csv.reader(data, delimiter=",")
            for i, linha in enumerate(data_list):
                if i == 1:
                    self.pos168 = linha[5].strip()

class lerregistrostc5tcr2pos17a19():
    def __init__(self):
        # ler registros do arquivo dadosOutgoing.csv onde contem os dados do arquivo de entrada e saida relacionados
        with open("dadosOutgoing.csv", "r") as data:
            data_list = csv.reader(data, delimiter=",")
            for i, linha in enumerate(data_list):
                if i == 1:
                    self.pos17a19 = linha[4].strip()

class validartc5tcr0pos168conteudoigualaD():
    def __init__(self, data_list):
        
        with open("dadosOutgoing.csv", "r") as data:
            data_list = csv.reader(data, delimiter=",")

            passou = ""
            falhou = ""
            for i, line_saida in enumerate(data_list):
                transactioncode_saida = line_saida[0]
                trandat_saida = line_saida[1]
                amt1_saida = line_saida[2]
                apprvcde_saida = line_saida[3]
                rretailerid_saida = line_saida[5]
                ptxaareimbursementattribute_saida = line_saida[4]
                if ptxaareimbursementattribute_saida == "D":
                    passou += transactioncode_saida+","+rretailerid_saida+","+trandat_saida+","+amt1_saida+","+apprvcde_saida+","+ptxaareimbursementattribute_saida+" -> passou\n"
                elif transactioncode_saida != "TRANSACTIONCODE":
                    falhou += transactioncode_saida+","+rretailerid_saida+","+trandat_saida+","+amt1_saida+","+apprvcde_saida+","+ptxaareimbursementattribute_saida+" -> falhou\n"

            # Salvando o resultado
            with open("tc5tcr0pos168.txt", "w") as file:
                file.write("Transacoes que passaram\n")
                file.write("TRANSACTIONCODE,PTXAARRETAILERID,PTXAATRANDAT,PTXAAAMT1,PTXAAAPPRVCDE,PASSOU\n")
                file.write(passou)
                file.write("\n")

                file.write("Transacoes que falharam\n")
                file.write("TRANSACTIONCODE,PTXAARRETAILERID,PTXAATRANDAT,PTXAAAMT1,PTXAAAPPRVCDE,FALHOU\n")
                file.write(falhou)

class validartc5tcr2pos17a19conteudoigualaAR():
    def __init__(self, data_list):
        
        with open("dadosOutgoing.csv", "r") as data:
            data_list = csv.reader(data, delimiter=",")

            passou = ""
            falhou = ""
            for i, line_saida in enumerate(data_list):
                transactioncode_saida = line_saida[0]
                trandat_saida = line_saida[1]
                amt1_saida = line_saida[2]
                apprvcde_saida = line_saida[3]
                rretailerid_saida = line_saida[5]
                ptxaacountrycode_saida = line_saida[6]
                if ptxaacountrycode_saida == "AR^":
                    passou += transactioncode_saida+","+rretailerid_saida+","+trandat_saida+","+amt1_saida+","+apprvcde_saida+","+ptxaacountrycode_saida+" -> passou\n"
                elif transactioncode_saida != "TRANSACTIONCODE":
                    falhou += transactioncode_saida+","+rretailerid_saida+","+trandat_saida+","+amt1_saida+","+apprvcde_saida+","+ptxaacountrycode_saida+" -> falhou\n"

            # Salvando o resultado
            with open("tc5tcr2pos17a19.txt", "w") as file:
                file.write("Transacoes que passaram\n")
                file.write("TRANSACTIONCODE,PTXAARRETAILERID,PTXAATRANDAT,PTXAAAMT1,PTXAAAPPRVCDE,PASSOU\n")
                file.write(passou)
                file.write("\n")

                file.write("Transacoes que falharam\n")
                file.write("TRANSACTIONCODE,PTXAARRETAILERID,PTXAATRANDAT,PTXAAAMT1,PTXAAAPPRVCDE,FALHOU\n")
                file.write(falhou)