
import pygame
from pathlib import Path
from datetime import datetime, timezone, timedelta

# ==========================================
# CONFIGURAÇÕES
# ==========================================

pygame.init()
pygame.joystick.init()

PASTA = Path(__file__).parent / "imagens"

ZONA_MORTA = 0.25

LARGURA = 800
ALTURA = 800

FUSO_HORARIO = timezone(timedelta(hours=-3))

tela = pygame.display.set_mode((LARGURA, ALTURA))

pygame.display.set_caption("Projeto MCVPy")

# ==========================================
# VERIFICAÇÃO DO CONTROLE
# ==========================================

if pygame.joystick.get_count() == 0:
    print("Nenhum controle encontrado!")
    pygame.quit()
    raise SystemExit

controle = pygame.joystick.Joystick(0)
controle.init()

print("Controle:", controle.get_name())

# ==========================================
# CARREGAMENTO DAS 16 IMAGENS
# ==========================================

combinacoes = [
    "XXXX", "OXXX", "XOXX", "XXOX",
    "XXXO", "OOXX", "OXOX", "OXXO",
    "XOOX", "XOXO", "XXOO", "OOOX",
    "OOXO", "OXOO", "XOOO", "OOOO"
]

imagens = {}

for nome in combinacoes:

    caminho = PASTA / f"{nome}.png"

    if not caminho.exists():
        print(f"Imagem não encontrada: {caminho}")
        pygame.quit()
        raise SystemExit

    imagens[nome] = pygame.image.load(
        str(caminho)
    ).convert_alpha()

# ==========================================
# CARREGAMENTO DOS BACKGROUNDS
# ==========================================

backgrounds = {}

for nome in ["diabackground", "noitebackground"]:

    caminho = PASTA / f"{nome}.png"

    if not caminho.exists():
        print(f"Background não encontrado: {caminho}")
        pygame.quit()
        raise SystemExit

    backgrounds[nome] = pygame.image.load(
        str(caminho)
    ).convert()

# ==========================================
# IDENTIFICAÇÃO DO HORÁRIO
# ==========================================

def obter_background():

    agora = datetime.now(FUSO_HORARIO)
    hora = agora.hour

    if 5 <= hora < 19:
        return "diabackground"

    return "noitebackground"

# ==========================================
# EXIBIÇÃO DAS IMAGENS
# ==========================================

def mostrar_imagem(combinacao, background):

    tela.blit(backgrounds[background], (0, 0))

    tela.blit(imagens[combinacao], (0, 0))

    pygame.display.flip()

# ==========================================
# INÍCIO DO PROGRAMA
# ==========================================

combinacao_atual = None
background_atual = None

executando = True

print("\nPrograma iniciado!")
print("Aguardando comandos do controle...\n")

relogio = pygame.time.Clock()

while executando:

    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            executando = False

    # ======================================
    # GRUPO 1
    # Face, analógico direito, R3 e START
    # ======================================

    grupo1 = any(
        controle.get_button(i)
        for i in [2, 1, 0, 3, 11, 9]
    )

    grupo1 = grupo1 or any(
        abs(controle.get_axis(i)) > ZONA_MORTA
        for i in [2, 3]
    )

    # ======================================
    # GRUPO 2
    # R1 e R2
    # ======================================

    grupo2 = any(
        controle.get_button(i)
        for i in [5, 7]
    )

    # ======================================
    # GRUPO 3
    # Direcional, analógico esquerdo,
    # L3 e SELECT
    # ======================================

    grupo3 = any(
        controle.get_button(i)
        for i in [10, 8]
    )

    grupo3 = grupo3 or controle.get_hat(0) != (0, 0)

    grupo3 = grupo3 or any(
        abs(controle.get_axis(i)) > ZONA_MORTA
        for i in [0, 1]
    )

    # ======================================
    # GRUPO 4
    # L1 e L2
    # ======================================

    grupo4 = any(
        controle.get_button(i)
        for i in [4, 6]
    )

    # ======================================
    # COMBINAÇÃO DOS GRUPOS
    # ======================================

    combinacao = "".join([
        "O" if grupo1 else "X",
        "O" if grupo2 else "X",
        "O" if grupo3 else "X",
        "O" if grupo4 else "X"
    ])

    # ======================================
    # VERIFICAÇÃO DO BACKGROUND
    # ======================================

    background = obter_background()

    # ======================================
    # ATUALIZAÇÃO DA TELA
    # ======================================

    if (
        combinacao != combinacao_atual
        or background != background_atual
    ):

        combinacao_atual = combinacao
        background_atual = background

        mostrar_imagem(
            combinacao_atual,
            background_atual
        )

        print(
            f"Combinação: {combinacao_atual} | "
            f"Background: {background_atual}"
        )

    relogio.tick(60)

pygame.quit()

print("Programa encerrado.")
