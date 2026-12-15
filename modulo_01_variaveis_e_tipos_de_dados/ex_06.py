empresa = "Feliz Farma"
insercoes_contratadas = 40
insercoes_realizadas = 25
valor_do_contrato = 2500.00

insercoes_pendentes = insercoes_contratadas - insercoes_realizadas

percentual = (insercoes_realizadas / insercoes_contratadas) * 100

valor_por_insercao = valor_do_contrato / insercoes_contratadas

print(f"Empresa: {empresa}")
print(f"Valor do contrato: R${valor_do_contrato:.2f}")
print(f"Total de inserções contratadas: {insercoes_contratadas}")
print(f"Total de inserções realizadas: {insercoes_realizadas}")
print(f"Total de inserções pendentes: {insercoes_pendentes}")
print(f"Percentual de inserções realizadas: {percentual:.2f}%")
print(f"Valor por inserção: R${valor_por_insercao:.2f}\n")

print(type(percentual))
print(type(valor_por_insercao))
print(type(insercoes_pendentes))

