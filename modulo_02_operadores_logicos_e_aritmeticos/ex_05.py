visualizacoes = 150000
meta_visualizacoes = 100000

seguidores = 58000
meta_seguidores = 60000

campanha_ativa = True

#Analisando Metas
meta_visualizacoes_e_campanha =  campanha_ativa and visualizacoes >= meta_visualizacoes
print(f"Meta de visualizações atingida -  {meta_visualizacoes_e_campanha}\n")

analisando_seguidores = seguidores >= meta_seguidores
print(f"Meta de seguidores atingida - {analisando_seguidores}\n")

#Resultado final da análise (duas formas de escrever a mesma expressão)
resultado = (campanha_ativa and visualizacoes >= meta_visualizacoes) or seguidores >= meta_seguidores
print(f"Resultado final da análise A: {resultado}\n")

resultado_b = campanha_ativa and (visualizacoes >= meta_visualizacoes or seguidores >= meta_seguidores)
print(f"Resultado final da análise B: {resultado_b}\n")
