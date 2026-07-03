import pygame

pygame.font.init()
font_hud   = pygame.font.SysFont("couriernew", 18, bold=True)
font_small = pygame.font.SysFont("couriernew", 15)

#desenhos
_icones_carregados = False
icone_seg   = None
icone_tiros = None
icone_vidas = None

def _carregar_icones():
    global _icones_carregados, icone_seg, icone_tiros, icone_vidas
    if _icones_carregados:
        return
    TAM = (22, 22)
    icone_seg   = pygame.transform.scale(pygame.image.load('assets/collectables/seguidor.png'), TAM)
    icone_tiros = pygame.transform.scale(pygame.image.load('assets/collectables/perfume-product.png'),    TAM)
    icone_vidas = pygame.transform.scale(pygame.image.load('assets/collectables/story.png'),       TAM)
    _icones_carregados = True

def desenhar_hud(surface, player):
    _carregar_icones()  #carrega só na primeira vez que o HUD for chamado

    seguidores_raw = player.follower_count
    seguidores     = seguidores_raw * 1000
    meta           = 1000
    tiros          = player.shot_count
    vidas          = player.life

    px, py = 4, 4
    pw, ph = 260, 130

    #Fundo semitransparente
    painel = pygame.Surface((pw, ph), pygame.SRCALPHA)
    painel.fill((0, 0, 0, 180))
    surface.blit(painel, (px, py))

    # bordinha branca + linha rosa
    pygame.draw.rect(surface, (255, 255, 255), (px, py, pw, ph), 1, border_radius=2)
    pygame.draw.line(surface, (255, 20, 147),
                     (px + 1, py + 8), (px + 1, py + ph - 8), 1)

    #titulo
    titulo = font_hud.render("WEGLOW", True, (255, 105, 180))
    surface.blit(titulo, (px + 12, py + 8))

    #seguidores
    surface.blit(icone_seg,  (px + 12, py + 38))
    surface.blit(font_hud.render(f"{seguidores:,}", True, (255, 255, 255)), (px + 38, py + 38))

    #tiros
    surface.blit(icone_tiros, (px + 12, py + 68))
    surface.blit(font_hud.render(f"{tiros}", True, (255, 255, 255)), (px + 38, py + 68))

    #vidas
    surface.blit(icone_vidas, (px + 140, py + 68))
    surface.blit(font_hud.render(f"{vidas}", True, (255, 255, 255)), (px + 166, py + 68))

    #barra de progresso
    surface.blit(font_small.render("Meta", True, (255, 255, 255)), (px + 12, py + 100))
    barra_x, barra_y = px + 12, py + 116
    barra_w = pw - 24
    prog = min(seguidores_raw / meta, 1.0) if meta > 0 else 0
    pygame.draw.rect(surface, (50, 50, 50),   (barra_x, barra_y, barra_w, 8))
    pygame.draw.rect(surface, (255, 20, 147), (barra_x, barra_y, int(barra_w * prog), 8))

def desenhar_seguidor_extra(surface, player, camera):
    if player.newfollow_timer <= 0:
        return

    progresso = (80 - player.newfollow_timer) / 80
    offset = int(progresso * 45)
    alpha  = int(255 * (player.newfollow_timer / 80))

    x_tela, y_tela, largura, altura = camera.apply(player)
    cx = x_tela + largura // 2
    cy = y_tela - offset - 20

    texto = font_hud.render(f"+{player.newfollow_amount * 1000:,}", True, (255, 220, 50))
    texto.set_alpha(alpha)
    rect = texto.get_rect(center=(cx, cy))
    surface.blit(texto, rect)

def desenhar_tiro_extra(surface, player, camera):
    if player.newshot_timer <= 0:
        return

    progresso = (80 - player.newshot_timer) / 80
    offset = int(progresso * 45)
    alpha  = int(255 * (player.newshot_timer / 80))

    x_tela, y_tela, largura, altura = camera.apply(player)
    cx = x_tela + largura // 2
    cy = y_tela - offset - 40

    texto = font_hud.render(f"+{player.newshot_amount} tiro(s)", True, (100, 200, 255))
    texto.set_alpha(alpha)
    rect = texto.get_rect(center=(cx, cy))
    surface.blit(texto, rect)

def desenhar_vida_extra(surface, player, camera):
    if player.newlife <= 0:
        return

    progresso = (80 - player.newlife) / 80
    offset = int(progresso * 45)
    alpha  = int(255 * (player.newlife / 80))

    x_tela, y_tela, largura, altura = camera.apply(player)
    cx = x_tela + largura // 2
    cy = y_tela - offset

    texto = font_hud.render("+1 VIDA", True, (255, 40, 90))
    texto.set_alpha(alpha)
    rect = texto.get_rect(center=(cx, cy))
    surface.blit(texto, rect)