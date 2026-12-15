# Entrada de dados
nome_da_campanha = input("Nome da campanha: ")
canal = input("Canal: ")

# Troca a vírgula por ponto para o float() aceitar
orcamento = float(input("Orçamento: ").replace(",", "."))
meta_de_alcance = int(input("Meta de alcance: "))
duracao = int(input("Duração (dias): "))

# Cálculos (com números)
orcamento_por_dia = orcamento / duracao
orcamento_por_mil_pessoas = (orcamento / meta_de_alcance) * 1000

# Textos para exibição: duas casas e vírgula no lugar do ponto
orcamento_texto = f"{orcamento:.2f}"
orcamento_texto = orcamento_texto.replace(".", ",")

orcamento_por_dia_texto = f"{orcamento_por_dia:.2f}"
orcamento_por_dia_texto = orcamento_por_dia_texto.replace(".", ",")

orcamento_por_mil_pessoas_texto = f"{orcamento_por_mil_pessoas:.2f}"
orcamento_por_mil_pessoas_texto = orcamento_por_mil_pessoas_texto.replace(".", ",")

# Resumo da campanha
print("=== RESUMO DA CAMPANHA ===")
print(f"Campanha: {nome_da_campanha}")
print(f"Canal: {canal}")
print(f"Orçamento: R$ {orcamento_texto}")
print(f"Meta de alcance: {meta_de_alcance} pessoas")
print(f"Duração: {duracao} dias")
print(f"Orçamento por dia: R$ {orcamento_por_dia_texto}")
print(f"Custo por mil pessoas: R$ {orcamento_por_mil_pessoas_texto}")