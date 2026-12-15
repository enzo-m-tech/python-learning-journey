insercoes_contratadas = 100
insercoes_realizadas = 25

insercoes_realizadas += 15
insercoes_realizadas += 20

insercoes_pendentes = insercoes_contratadas - insercoes_realizadas

percentual = (insercoes_realizadas / insercoes_contratadas) * 100

print(f" Total de inserções contratadas:{insercoes_contratadas}")
print(f" Total de inserções realizadas:{insercoes_realizadas}")
print(f" Total de inserções pendentes:{insercoes_pendentes}")
print(f" Percentual de inserções realizadas:{percentual:.2f}%")
