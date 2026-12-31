# Junk Band: Tap It, Trash Plays It

Tap a rhythm on one button and a Raspberry Pi Pico H
plays it back on a can, a bottle and a box.

## Parts
- Raspberry Pi Pico H
- 3 x MG90S servos
- 2200uF 16V capacitor
- 5V supply with USB-C breakout board
- Push button

## Wiring
- Servo signals: GP15, GP14, GP13
- Button: GP16 to GND
- LEDs (optional): GP10, GP11, GP12, each with 330 ohm to GND
- Servo power: 5V supply; its GND joined to Pico GND

## Run
Save main.py to the Pico, tap a rhythm, wait 2 seconds.
