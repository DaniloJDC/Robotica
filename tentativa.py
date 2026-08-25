from hub import port, motion_sensor
import motor
import color_sensor
import runloop
import time

velocidade = 100

async def seguidor(tempo):
    inicio = time.ticks_ms()
    while time.ticks_diff(time.tick_ms(), inicio) < tempo:
        esquerda = color_sensor.color(port.C)
        direita = color_sensor.color(port.D)

        if esquerda == color_sensor.BLACK and direita == color_sensor.BLACK:
            motor.run(port.A, velocidade)
            motor.run(port.B, velocidade)

        elif esquerda == color_sensor.BLACK and direita == color_sensor.WHITE:
            motor.run(port.A, velocidade)
            motor.run(port.B, velocidade)

        elif esquerda == color_sensor.WHITE and direita == color_sensor.BLACK:
            motor.run(port.A, -velocidade)
            motor.run(port.B, velocidade)

        elif esquerda == color_sensor.WHITE and direita == color_sensor.WHITE:
            motor.run(port.A, velocidade)
            motor.run(port.B, velocidade)

        await runloop.sleep_ms(10)

    motor.stop(port.A)
    motor.stop(port.B)

async def agarra ():
    motor.run_for_degrees(port.E, -180, 300)

async def fgarra ():
    motor.run_for_degrees(port.E, 180, 300)

async def noventa(grau, direcao):
    motion_sensor.reset_yaw(0)

    if direcao == "d":
        motor.run(port.A, -velocidade)
        motor.run(port.B, velocidade)
        alvo = grau * 10

        while motion_sensor.tilt_angles()[0] < alvo:
            await runloop.sleep_ms(10)

    elif direcao == "e":
        motor.run(port.A, velocidade)
        motor.run(port.B, -velocidade)
        alvo = grau * 10

        while motion_sensor.tilt_angles()[0] > -alvo:
            await runloop.sleep_ms(10)

    motor.stop(port.A)
    motor.stop(port.B)

async def main():

    pass

runloop.run(main())