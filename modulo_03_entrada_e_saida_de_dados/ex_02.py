# Solicita as informações necessárias para montar o plano de publicação
nome_do_evento = input("Nome do evento: ")
total_de_fotos_selecionadas = int(input("Total de fotos selecionadas: "))
fotos_porcarrosel = int(input("Fotos por carrossel: "))
dias_para_publicar = int(input("Dias para a equipe publicar: "))

# Calcula quantos carrosséis completos podem ser montados
carroseis_completos = total_de_fotos_selecionadas // fotos_porcarrosel

# Calcula quantas fotos sobram após montar os carrosséis completos
fotos_que_sobram = total_de_fotos_selecionadas % fotos_porcarrosel

# Adiciona um carrossel caso existam fotos restantes
total_carrosseis_a_publicar = carroseis_completos + (fotos_que_sobram > 0)

# Calcula a média de carrosséis que devem ser publicados por dia
media_de_carroseis_por_dia = total_carrosseis_a_publicar / dias_para_publicar

# Exibe o resumo do plano de publicação

print(
"=== PLANO DE PUBLICAÇÃO ===\n"
f"Evento: {nome_do_evento}\n"
f"Fotos selecionadas: {total_de_fotos_selecionadas}\n"
f"Carroséis completos ({fotos_porcarrosel} fotos): {carroseis_completos}\n"
f"Fotos que sobram: {fotos_que_sobram}\n"
f"Total de carrosséis a publicar: {total_carrosseis_a_publicar}\n"
f"Média de carrosséis por dia: {f'{media_de_carroseis_por_dia:.1f}'.replace('.', ',')}"
)