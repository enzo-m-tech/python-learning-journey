materiais_disponiveis = [
    "banner",
    "camiseta",
    "video",
    "fotografia",
    "stories"
]

material_escolhido = "video"
material_indisponivel = "panfleto"

responsavel = None

video_disponivel = material_escolhido in materiais_disponiveis
print(video_disponivel)

panfleto_nao_disponivel = material_indisponivel not in materiais_disponiveis
print(panfleto_nao_disponivel)

camisa_disponivel = "camiseta" in materiais_disponiveis
print(camisa_disponivel)

print(responsavel is not None)
print(responsavel is None)