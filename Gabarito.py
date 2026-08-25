from hub import port, motion_sensor
import motor
import color_sensor
import runloop
import time


VELOCIDADE = 300


# ==========================================
# SEGUIR A LINHA POR UM DETERMINADO TEMPO
# ==========================================

async def seguir_linha(tempo):

    inicio = time.ticks_ms()

    while time.ticks_diff(time.ticks_ms(), inicio) < tempo:

        esquerda = color_sensor.color(port.C)
        direita = color_sensor.color(port.D)

        # Sensor esquerdo vê preto
        # Sensor direito vê branco
        if esquerda == color_sensor.BLACK and direita == color_sensor.WHITE:
            motor.run(port.A, -VELOCIDADE)
            motor.run(port.B, VELOCIDADE)

        # Sensor esquerdo vê branco
        # Sensor direito vê preto
        elif esquerda == color_sensor.WHITE and direita == color_sensor.BLACK:
            motor.run(port.A, VELOCIDADE)
            motor.run(port.B, -VELOCIDADE)

        # Os dois sensores veem branco
        elif esquerda == color_sensor.WHITE and direita == color_sensor.WHITE:
            motor.run(port.A, VELOCIDADE)
            motor.run(port.B, VELOCIDADE)

        # Os dois sensores veem preto
        else:
            motor.stop(port.A)
            motor.stop(port.B)

        await runloop.sleep_ms(10)

    motor.stop(port.A)
    motor.stop(port.B)


# ==========================================
# VIRAR QUALQUER QUANTIDADE DE GRAUS
# ==========================================

async def virar(graus, direcao):

    # Zera o giroscópio antes de começar a curva
    motion_sensor.reset_yaw(0)

    # --------------------------------------
    # GIRAR PARA A DIREITA
    # --------------------------------------

    if direcao == "direita":

        motor.run(port.A, VELOCIDADE)
        motor.run(port.B, -VELOCIDADE)

        # 1 grau = 10 unidades do giroscópio
        alvo = graus * 10

        while motion_sensor.tilt_angles()[0] < alvo:
            await runloop.sleep_ms(10)

    # --------------------------------------
    # GIRAR PARA A ESQUERDA
    # --------------------------------------

    elif direcao == "esquerda":

        motor.run(port.A, -VELOCIDADE)
        motor.run(port.B, VELOCIDADE)

        alvo = graus * 10

        while motion_sensor.tilt_angles()[0] > -alvo:
            await runloop.sleep_ms(10)

    # Para os motores
    motor.stop(port.A)
    motor.stop(port.B)


# ==========================================
# FECHAR A GARRA
# ==========================================

async def fechar_garra():

    motor.run_for_degrees(port.E, 180, 300)


# ==========================================
# ABRIR A GARRA
# ==========================================

async def abrir_garra():

    motor.run_for_degrees(port.E, -180, 300)


# ==========================================
# PROGRAMA PRINCIPAL
# ==========================================

async def main():

    # --------------------------------------
    # 1. Vai até o objeto
    # --------------------------------------

    await seguir_linha(5000)

    # --------------------------------------
    # 2. Pega o objeto
    # --------------------------------------

    await fechar_garra()

    await runloop.sleep_ms(1000)

    # --------------------------------------
    # 3. Vira 90° para a direita
    # --------------------------------------

    await virar(90, "direita")

    await runloop.sleep_ms(500)

    # --------------------------------------
    # 4. Continua seguindo
    # --------------------------------------

    await seguir_linha(3000)

    # --------------------------------------
    # 5. Vira 45° para a esquerda
    # --------------------------------------

    await virar(45, "esquerda")

    await runloop.sleep_ms(500)

    # --------------------------------------
    # 6. Continua seguindo
    # --------------------------------------

    await seguir_linha(4000)

    # --------------------------------------
    # 7. Vira 90° para a esquerda
    # --------------------------------------

    await virar(90, "esquerda")

    await runloop.sleep_ms(500)

    # --------------------------------------
    # 8. Vai até o local de entrega
    # --------------------------------------

    await seguir_linha(3000)

    # --------------------------------------
    # 9. Solta o objeto
    # --------------------------------------

    await abrir_garra()


# ==========================================
# INICIAR PROGRAMA
# ==========================================

runloop.run(main())