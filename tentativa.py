from hub import port, motion_sensor
import motor
import color_sensor
import runloop
import time

VELOCIDADE = 300

async def seguidor (tempo):
    inicio = time.ticks_ms()
    esquerda = color_sensor.color(port.C)
    direita = color_sensor.color(port.D)
    while time.ticks_diff(time.ticks_ms(), inicio):
        if esquerda == color_sensor.BLACK and direita == color_sensor.BLACK:
            motor.run(port.A, VELOCIDADE)


async def noventa (grau, direcao):
    motion_sensor.reset_yaw(0)

    if direcao == "d":
        motor.run(port.A, VELOCIDADE)
        motor.run(port.B, -VELOCIDADE)

        alvo = grau * 10
        while motion_sensor.tilt_angless()[0] < alvo:
            await runloop.ticks_ms(10)         

async def agarra():
    motor.run_for_degrees(180, 300)

async def fgarra():

async def missao():

runloop(missao())