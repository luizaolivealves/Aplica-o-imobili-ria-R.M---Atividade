import csv
import os
from datetime import datetime, timedelta
from pathlib import Path

class Imovel:
    def __init__(self, tipo, valor_base):
        self.tipo = tipo
        self.valor_base = valor_base
        self.quartos = 1
        self.vagas_garagem = 0
        self.tem_criancas = True
    
    def __str__(self):
        return f"Imóvel: {self.tipo}, Quartos: {self.quartos}, Vagas: {self.vagas_garagem}, Crianças: {'Sim' if self.tem_criancas else 'Não'}"

class OrcamentoAluguel:
    def __init__(self, imovel):
        self.imovel = imovel
        self.valor_contrato = 2000.00
        self.valor_mensal = 0.0
    
    def calcular_aluguel_mensal(self):
        """Calcula o valor mensal do aluguel aplicando todas as regras"""
        valor = self.imovel.valor_base
        
        if self.imovel.tipo == "APARTAMENTO" and self.imovel.quartos > 1:
            valor += 200 * (self.imovel.quartos - 1)
        elif self.imovel.tipo == "CASA" and self.imovel.quartos > 1:
            valor += 250 * (self.imovel.quartos - 1)
        
        if self.imovel.tipo in ["APARTAMENTO", "CASA"]:
            valor += 300 * self.imovel.vagas_garagem
        elif self.imovel.tipo == "ESTUDIO":
            if self.imovel.vagas_garagem > 0:
                valor += 250
                if self.imovel.vagas_garagem > 2:
                    valor += 60 * (self.imovel.vagas_garagem - 2)
        
        if self.imovel.tipo == "APARTAMENTO" and not self.imovel.tem_criancas:
            valor *= 0.95  
        
        self.valor_mensal = valor
        return valor
    
    def calcular_parcelas_contrato(self, num_parcelas=5):
        """Calcula o valor das parcelas do contrato"""
        if num_parcelas < 1 or num_parcelas > 5:
            num_parcelas = 5
        return self.valor_contrato / num_parcelas
    
    def gerar_csv_detalhado(self, filename=None):
        """Gera um CSV detalhado com breakdown completo dos valores"""
        try:
            if filename is None:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"orcamento_detalhado_{timestamp}.csv"
            
            valor_base = self.imovel.valor_base
            valor_mensal = self.calcular_aluguel_mensal()
            
            with open(filename, 'w', newline='', encoding='utf-8-sig') as csvfile:
                writer = csv.writer(csvfile)
                
                writer.writerow(["ORÇAMENTO DE ALUGUEL - R.M IMÓVEIS"])
                writer.writerow([f"Data de Emissão: {datetime.now().strftime('%d/%m/%Y %H:%M')}"])
                writer.writerow([])
                
                writer.writerow(["INFORMAÇÕES DO IMÓVEL"])
                writer.writerow(["Tipo", self.imovel.tipo])
                writer.writerow(["Quartos", self.imovel.quartos])
                writer.writerow(["Vagas Garagem", self.imovel.vagas_garagem])
                writer.writerow(["Com Crianças", "Sim" if self.imovel.tem_criancas else "Não"])
                writer.writerow([])
                
                writer.writerow(["COMPOSIÇÃO DO VALOR MENSAL"])
                writer.writerow(["Descrição", "Valor (R$)"])
                writer.writerow(["Valor Base", f"{valor_base:.2f}"])
                
                total_acrescimos = 0
                if self.imovel.tipo == "APARTAMENTO" and self.imovel.quartos > 1:
                    acrescimo_quartos = 200 * (self.imovel.quartos - 1)
                    writer.writerow([f"Acréscimo Quartos (+{self.imovel.quartos-1})", f"+{acrescimo_quartos:.2f}"])
                    total_acrescimos += acrescimo_quartos
                elif self.imovel.tipo == "CASA" and self.imovel.quartos > 1:
                    acrescimo_quartos = 250 * (self.imovel.quartos - 1)
                    writer.writerow([f"Acréscimo Quartos (+{self.imovel.quartos-1})", f"+{acrescimo_quartos:.2f}"])
                    total_acrescimos += acrescimo_quartos
                
                if self.imovel.tipo in ["APARTAMENTO", "CASA"] and self.imovel.vagas_garagem > 0:
                    acrescimo_garagem = 300 * self.imovel.vagas_garagem
                    writer.writerow([f"Acréscimo Garagem (+{self.imovel.vagas_garagem})", f"+{acrescimo_garagem:.2f}"])
                    total_acrescimos += acrescimo_garagem
                elif self.imovel.tipo == "ESTUDIO" and self.imovel.vagas_garagem > 0:
                    acrescimo_garagem = 250 + (60 * max(0, self.imovel.vagas_garagem - 2))
                    writer.writerow([f"Acréscimo Estacionamento (+{self.imovel.vagas_garagem})", f"+{acrescimo_garagem:.2f}"])
                    total_acrescimos += acrescimo_garagem
                
                total_descontos = 0
                if self.imovel.tipo == "APARTAMENTO" and not self.imovel.tem_criancas:
                    desconto = valor_base * 0.05
                    writer.writerow(["Desconto Sem Crianças (5%)", f"-{desconto:.2f}"])
                    total_descontos += desconto
                
                writer.writerow([])
                writer.writerow(["Subtotal", f"{valor_base + total_acrescimos - total_descontos:.2f}"])
                writer.writerow([])
                writer.writerow(["VALOR FINAL DO ALUGUEL MENSAL", f"R$ {valor_mensal:.2f}"])
                writer.writerow([])
                
                writer.writerow(["DETALHES DO CONTRATO"])
                valor_parcela_contrato = self.calcular_parcelas_contrato()
                writer.writerow(["Valor do Contrato", f"R$ {self.valor_contrato:.2f}"])
                writer.writerow(["Parcelas do Contrato", f"5x de R$ {valor_parcela_contrato:.2f}"])
                writer.writerow([])
                
                writer.writerow(["PARCELAS ANUAIS DO ALUGUEL"])
                writer.writerow(["Mês", "Data Vencimento", "Valor (R$)"])
                
                data_base = datetime.now()
                for i in range(12):
                    data_vencimento = data_base + timedelta(days=30 * (i + 1))
                    writer.writerow([
                        i + 1,
                        data_vencimento.strftime('%d/%m/%Y'),
                        f"{valor_mensal:.2f}"
                    ])
                
                writer.writerow([])
                writer.writerow(["TOTAL ANUAL DO ALUGUEL", f"R$ {valor_mensal * 12:.2f}"])
                writer.writerow(["TOTAL GERAL (Aluguel + Contrato)", f"R$ {(valor_mensal * 12) + self.valor_contrato:.2f}"])
            
            file_path = Path(filename).absolute()
            
            return {
                'sucesso': True,
                'arquivo': filename,
                'caminho_absoluto': str(file_path),
                'valor_mensal': f"R$ {valor_mensal:.2f}",
                'valor_anual': f"R$ {valor_mensal * 12:.2f}"
            }
            
        except PermissionError:
            print("Erro: Permissão negada para escrever o arquivo.")
            return {'sucesso': False, 'erro': 'Permissão negada'}
        except Exception as e:
            print(f"Erro ao gerar CSV: {e}")
            return {'sucesso': False, 'erro': str(e)}

    def exibir_orcamento(self, num_parcelas_contrato=5):
        """Exibe o orçamento completo formatado"""
        valor_mensal = self.calcular_aluguel_mensal()
        valor_parcela_contrato = self.calcular_parcelas_contrato(num_parcelas_contrato)
        
        print("\n" + "="*50)
        print("          ORÇAMENTO DE ALUGUEL - R.M IMÓVEIS")
        print("="*50)
        print(f"Tipo do Imóvel: {self.imovel.tipo}")
        print(f"Quantidade de Quartos: {self.imovel.quartos}")
        print(f"Vagas de Garagem: {self.imovel.vagas_garagem}")
        print(f"Possui Crianças: {'Sim' if self.imovel.tem_criancas else 'Não'}")
        print("-"*50)
        print(f"VALOR DO ALUGUEL MENSAL: R$ {valor_mensal:.2f}")
        print(f"VALOR DO CONTRATO: R$ {self.valor_contrato:.2f}")
        print(f"PARCELAS DO CONTRATO: {num_parcelas_contrato}x de R$ {valor_parcela_contrato:.2f}")
        print("="*50)

def criar_imovel_tipo(tipo):
    """Cria um imóvel baseado no tipo selecionado"""
    tipos_validos = {
        "1": ("APARTAMENTO", 700.00),
        "2": ("CASA", 900.00),
        "3": ("ESTUDIO", 1200.00)
    }
    
    if tipo in tipos_validos:
        nome_tipo, valor_base = tipos_validos[tipo]
        return Imovel(nome_tipo, valor_base)
    else:
        return None

def obter_entrada_int(mensagem, min_val=1, max_val=10):
    """Obtém entrada inteira validada do usuário"""
    while True:
        try:
            valor = int(input(mensagem))
            if min_val <= valor <= max_val:
                return valor
            else:
                print(f"Por favor, digite um valor entre {min_val} e {max_val}.")
        except ValueError:
            print("Por favor, digite um número válido.")

def obter_entrada_sim_nao(mensagem):
    """Obtém entrada Sim/Não do usuário"""
    while True:
        resposta = input(mensagem).strip().upper()
        if resposta in ['S', 'SIM', 'Y', 'YES']:
            return True
        elif resposta in ['N', 'NÃO', 'NAO', 'NO']:
            return False
        else:
            print("Por favor, digite S para Sim ou N para Não.")

def main():
    print("="*60)
    print("    SISTEMA DE ORÇAMENTO - R.M IMÓVEIS")
    print("="*60)
    
    print("\nSelecione o tipo de imóvel:")
    print("1 - Apartamento (R$ 700,00 base)")
    print("2 - Casa (R$ 900,00 base)") 
    print("3 - Estúdio (R$ 1.200,00 base)")
    
    while True:
        tipo_imovel = input("\nDigite a opção (1-3): ").strip()
        imovel = criar_imovel_tipo(tipo_imovel)
        
        if imovel:
            break
        else:
            print("Opção inválida! Digite 1, 2 ou 3.")
    
    print(f"\nConfigurando {imovel.tipo}:")
    
    if imovel.tipo in ["APARTAMENTO", "CASA"]:
        imovel.quartos = obter_entrada_int("Quantidade de quartos (1-5): ", 1, 5)

    if imovel.tipo == "ESTUDIO":
        imovel.vagas_garagem = obter_entrada_int("Quantidade de vagas de estacionamento (0-5): ", 0, 5)
    else:
        imovel.vagas_garagem = obter_entrada_int("Quantidade de vagas de garagem (0-3): ", 0, 3)
    
    if imovel.tipo == "APARTAMENTO":
        imovel.tem_criancas = obter_entrada_sim_nao("Possui crianças? (S/N): ")
    
    parcelas_contrato = obter_entrada_int("\nNúmero de parcelas para o contrato (1-5): ", 1, 5)
    
    orcamento = OrcamentoAluguel(imovel)
    orcamento.exibir_orcamento(parcelas_contrato)
    
    print("\nDeseja gerar o arquivo CSV detalhado com todos os valores?")
    gerar_csv = obter_entrada_sim_nao("Gerar CSV detalhado? (S/N): ")
    
    if gerar_csv:
        print("\nGerando CSV detalhado...")
        resultado = orcamento.gerar_csv_detalhado()
        
        if resultado['sucesso']:
            print(f"CSV gerado com sucesso!")
        else:
            print(f"Erro ao gerar CSV: {resultado['erro']}")
    
    print("\nObrigado por utilizar o sistema R.M Imóveis!")

if __name__ == "__main__":
    main()
