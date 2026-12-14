
import pygame
import time

pygame.init()
pygame.joystick.init()

print("=" * 55)
print("          IDENTIFICADOR DE CONTROLE")
print("=" * 55)

quantidade = pygame.joystick.get_count()

if quantidade == 0:
    print("\nNenhum controle encontrado!")
    print("Conecte seu controle e execute novamente.")
    input("\nPressione ENTER para sair...")
    pygame.quit()
    raise SystemExit

print(f"\nControles encontrados: {quantidade}")

for i in range(quantidade):
    dispositivo = pygame.joystick.Joystick(i)
    dispositivo.init()

    print(f"\n[{i}] {dispositivo.get_name()}")
    print("Botões:", dispositivo.get_numbuttons())
    print("Eixos:", dispositivo.get_numaxes())
    print("HATs:", dispositivo.get_numhats())

controle = pygame.joystick.Joystick(0)
controle.init()

print("\n" + "=" * 55)
print("CONTROLE SELECIONADO:", controle.get_name())
print("=" * 55)

print("\nFaça os testes na ordem que vou indicar.")
print("Pressione e solte cada botão separadamente.")
print("Nos analógicos, mova somente o indicado.")
print("Pressione CTRL+C para encerrar.\n")

botoes_anteriores = {}
eixos_anteriores = {}
hats_anteriores = {}

try:
    while True:
        pygame.event.pump()

        # BOTÕES
        for i in range(controle.get_numbuttons()):
            estado = controle.get_button(i)

            if botoes_anteriores.get(i) != estado:
                if estado:
                    print(f"[BOTÃO {i}] PRESSIONADO")
                else:
                    print(f"[BOTÃO {i}] SOLTO")

                botoes_anteriores[i] = estado

        # EIXOS ANALÓGICOS E GATILHOS
        for i in range(controle.get_numaxes()):
            valor = round(controle.get_axis(i), 2)
            anterior = eixos_anteriores.get(i)

            if anterior is None or abs(valor - anterior) >= 0.10:
                print(f"[EIXO {i}] Valor: {valor}")
                eixos_anteriores[i] = valor

        # DIRECIONAL DIGITAL
        for i in range(controle.get_numhats()):
            valor = controle.get_hat(i)

            if hats_anteriores.get(i) != valor:
                print(f"[HAT {i}] Direcional: {valor}")
                hats_anteriores[i] = valor

        time.sleep(0.02)

except KeyboardInterrupt:
    print("\n\nTeste encerrado.")

finally:
    pygame.quit()
