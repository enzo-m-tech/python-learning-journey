from operator import and_

arte_aprovada = True
legenda_aprovada = True
video_finalizado = False

# 1. Arte e legenda foram aprovadas?
arte_e_legenda = arte_aprovada and legenda_aprovada
print(arte_e_legenda)

# 2. Arte ou vídeo foram finalizados?
arte_ou_video = arte_aprovada or video_finalizado
print(arte_ou_video)


# 3. O vídeo ainda não foi finalizado?
video_nao_finalizado = not video_finalizado
print(video_nao_finalizado)


# 4. Todos os requisitos foram atendidos?
todos_requisitos = arte_aprovada and legenda_aprovada and  video_finalizado
print(todos_requisitos)

# 5. A arte foi aprovada, mas o vídeo não foi finalizado?
arte_aprovada_video_pendente = arte_aprovada and not video_finalizado
print(arte_aprovada_video_pendente)


