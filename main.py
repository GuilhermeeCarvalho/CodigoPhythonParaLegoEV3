#!/usr/bin/env pybricks-micropython
from pybricks.hubs import EV3Brick
from pybricks.ev3devices import (Motor, ColorSensor, UltrasonicSensor, InfraredSensor)
# <<< ALTERAÇÃO AQUI: Adicionado 'Button' para podermos usá-lo >>>
from pybricks.parameters import Port, Stop, Button
from pybricks.tools import wait
from pybricks.robotics import DriveBase
from pybricks.media.ev3dev import SoundFile

# --- 1. INICIALIZAÇÃO DOS OBJETOS ---
ev3 = EV3Brick()

# Motores (Portas B e C)
left_motor = Motor(Port.B)
right_motor = Motor(Port.C)

# --- ATENÇÃO: Portas atualizadas conforme sua nova montagem! ---
infrared_sensor = InfraredSensor(Port.S1)
color_sensor = ColorSensor(Port.S3) # Sensor de cor

# Base do Robô
robot = DriveBase(left_motor, right_motor, wheel_diameter=56, axle_track=120)

# --- 2. CONSTANTES E CALIBRAÇÃO ---
# Ajuste estes valores para otimizar o robô NO LOCAL DA COMPETIÇÃO!
WHITE_LINE_THRESHOLD = 20      # Limite de reflexão para a linha branca

# Constantes de Ataque
IR_ATTACK_PROXIMITY = 75        # Limite de proximidade para o ataque do IR (0-100). MENOR = MAIS PERTO.
ATTACK_SPEED = -1000            # Velocidade de ataque padrão/longa distância (reduzida).
IR_ATTACK_SPEED = -700          # Velocidade de ataque a curta distância (reduzida).
INVERT_ATCK = 1 
cont = 0 
# Constantes de Manobra
RETREAT_DISTANCE = 150        # Distância de recuo ao ver a linha.
SMART_TURN_ANGLE = 50          # Ângulo de giro para a fuga da borda.

# Constantes de Busca Ativa
SEARCH_SPEED = -300           # Velocidade de avanço durante a busca (reduzida para segurança).
SEARCH_CURVE_RATE = 150         # Agressividade da curva na busca.

# Helper: frenagem ativa com pequena espera para estabilizar antes de manobrar
def emergency_stop():
    # Usa frenagem (não coast) e aguarda para reduzir inércia
    robot.stop(Stop.BRAKE)
    wait(150)

# --- 3. PROGRAMA PRINCIPAL ---

# <<< ALTERAÇÃO AQUI: Bloco de espera pelo botão foi adicionado >>>
# Exibe uma mensagem na tela do EV3
ev3.screen.clear()
ev3.screen.print("Pressione o botao")
ev3.screen.print("central para")
ev3.screen.print("iniciar.")

# Espera até que o botão do centro seja pressionado
while Button.CENTER not in ev3.buttons.pressed():
    wait(100) # Pausa para não sobrecarregar o processador

# Confirmação de início
ev3.speaker.beep()
ev3.screen.clear()
ev3.screen.print("INICIANDO!")
wait(5200) # Pequena pausa para o operador se afastar

# Loop principal de combate
while True:

    if infrared_sensor.distance() <= IR_ATTACK_PROXIMITY:
        print("FORÇA TOTAL!")
        robot.drive(ATTACK_SPEED, 0)
        cont += 1
        if cont == 1:
            INVERT_ATCK *= -1
        continue

    # --- PRIORIDADE 4: PROCURAR OPONENTE (BUSCA ATIVA) ---
    else:
        cont = 0
        robot.drive(SEARCH_SPEED, SEARCH_CURVE_RATE*INVERT_ATCK)

    wait(10)