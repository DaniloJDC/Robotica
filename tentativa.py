from hub import port, motion_sensor
import motor
import color_sensor
import runloop
import time

VELOCIDADE = 300

async def seguidor(tempo):

    inicio = time.ticks_ms()

    while time.ticks_diff(time.ticks_ms(), inicio) < tempo:
        esquerda = color_sensor.color(port.C)
        direita = color_sensor.color(port.D)

        if esquerda == color_sensor.BLACK and direita == color_sensor.BLACK:
            motor.run(port.A, VELOCIDADE)
            motor.run(port.B, VELOCIDADE)

        elif esquerda == color_sensor.BLACK and direita == color_sensor.WHITE:
            motor.run(port.A, -VELOCIDADE)
            motor.run(port.B, VELOCIDADE)

        elif esquerda == color_sensor.WHITE and direita == color_sensor.BLACK:
            motor.run(port.A, VELOCIDADE)
            motor.run(port.B, -VELOCIDADE)

        else:
            motor.run(port.A, VELOCIDADE)
            motor.run(port.B, VELOCIDADE)

        await runloop.sleep_ms(10)

    motor.stop(port.A)
    motor.stop(port.B)

async def noventa(grau, direcao):
    motion_sensor.reset_yaw(0)

    if direcao == "d":
        alvo = grau * 10

        motor.run(port.A, VELOCIDADE)
        motor.run(port.B, -VELOCIDADE)

        while motion_sensor.tilt_angles()[0] < alvo:
            await runloop.sleep_ms(10)

    elif direcao == "e":
        alvo = grau * 10

        motor.run(port.A, -VELOCIDADE)
        motor.run(port.B, VELOCIDADE)

        while motion_sensor.tilt_angles()[0] > -alvo:
            await runloop.sleep_ms(10)

    motor.stop(port.A)
    motor.stop(port.B)

async def agarra():
    motor.run_for_degrees(port.E, -180, 300)

async def fgarra():
    motor.run_for_degrees(port.E, 180, 300)

async def missao():
    pass
runloop.run(missao())