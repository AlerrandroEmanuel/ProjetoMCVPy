
import os

# Permite receber eventos do controle mesmo quando a janela perde o foco.
# Precisa ser definido antes de inicializar o Pygame.
os.environ["SDL_JOYSTICK_ALLOW_BACKGROUND_EVENTS"] = "1"

import pygame
from pathlib import Path
from datetime import datetime, timezone, timedelta


# CONFIGURAÇÕES
PASTA = Path(__file__).parent / "imagens"

ZONA_MORTA = 0.25

LARGURA = 800
ALTURA = 800

FUSO_HORARIO = timezone(timedelta(hours=-3))


# INICIALIZAÇÃO
pygame.init()
pygame.joystick.init()

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Projeto MCVPy")

relogio = pygame.time.Clock()


# CONTROLE
if pygame.joystick.get_count() == 0:
    print("Nenhum controle foi encontrado!")
    pygame.quit()
    raise SystemExit

controle = pygame.joystick.Joystick(0)
controle.init()

print("Controle conectado:", controle.get_name())


# CARREGAMENTO DAS IMAGENS
combinacoes = [
    "XXXX", "OXXX", "XOXX", "XXOX",
    "XXXO", "OOXX", "OXOX", "OXXO",
    "XOOX", "XOXO", "XXOO", "OOOX",
    "OOXO", "OXOO", "XOOO", "OOOO"
]

imagens = {}

for combinacao in combinacoes:
    caminho = PASTA / f"{combinacao}.png"
    imagens[combinacao] = pygame.image.load(caminho).convert_alpha()

background_dia = pygame.image.load(
    PASTA / "diabackground.png"
).convert()

background_noite = pygame.image.load(
    PASTA / "noitebackground.png"
).convert()


# FUNÇÕES
def obter_background():
    hora = datetime.now(FUSO_HORARIO).hour

    if 5 <= hora < 19:
        return background_dia

    return background_noite


def mostrar_imagem(combinacao, background):
    tela.blit(background, (0, 0))
    tela.blit(imagens[combinacao], (0, 0))
    pygame.display.flip()


def eixo_ativo(valor):
    return abs(valor) > ZONA_MORTA


# ESTADO INICIAL
combinacao_atual = None
background_atual = None

executando = True


# LOOP PRINCIPAL
while executando:

    # Processamento dos eventos
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            executando = False

    # GRUPO 1:
    # Botões principais, analógico direito, R3 e START
    grupo1 = (
        controle.get_button(2) or  # Cross
        controle.get_button(1) or  # Circle
        controle.get_button(0) or  # Triangle
        controle.get_button(3) or  # Square
        controle.get_button(11) or # R3
        controle.get_button(9) or  # START
        eixo_ativo(controle.get_axis(2)) or
        eixo_ativo(controle.get_axis(3))
    )

    # GRUPO 2:
    # R1 e R2
    grupo2 = (
        controle.get_button(5) or  # R1
        controle.get_button(7)     # R2
    )

    # GRUPO 3:
    # Direcional, analógico esquerdo, L3 e SELECT
    hat = controle.get_hat(0)

    grupo3 = (
        hat != (0, 0) or
        controle.get_button(10) or  # L3
        controle.get_button(8) or   # SELECT
        eixo_ativo(controle.get_axis(0)) or
        eixo_ativo(controle.get_axis(1))
    )

    # GRUPO 4:
    # L1 e L2
    grupo4 = (
        controle.get_button(4) or  # L1
        controle.get_button(6)     # L2
    )

    # MONTAGEM DA COMBINAÇÃO
    combinacao = (
        ("O" if grupo1 else "X") +
        ("O" if grupo2 else "X") +
        ("O" if grupo3 else "X") +
        ("O" if grupo4 else "X")
    )

    # VERIFICAÇÃO DO BACKGROUND
    background = obter_background()

    # ATUALIZAÇÃO DA TELA SOMENTE QUANDO NECESSÁRIO
    if (
        combinacao != combinacao_atual or
        background != background_atual
    ):
        mostrar_imagem(combinacao, background)

        combinacao_atual = combinacao
        background_atual = background

    relogio.tick(60)


# ENCERRAMENTO
pygame.quit()
