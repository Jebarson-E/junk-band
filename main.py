from machine import Pin, PWM
from time import sleep_ms, ticks_ms, ticks_diff

servos = [PWM(Pin(p)) for p in (15, 14, 13)]
leds = [Pin(p, Pin.OUT) for p in (10, 11, 12)]
button = Pin(16, Pin.IN, Pin.PULL_UP)

def move(s, us):
    s.duty_ns(us * 1000)

for s in servos:
    s.freq(50)
    move(s, 1200)

def wait_press(timeout=None):
    start = ticks_ms()
    while button.value():
        if timeout and ticks_diff(ticks_ms(), start) > timeout:
            return None
    t = ticks_ms()
    sleep_ms(30)
    while not button.value():
        sleep_ms(5)
    sleep_ms(30)
    return t

while True:
    beats = [wait_press()]      # first press
    for led in leds:
        led.on()                # recording
    while True:
        t = wait_press(2000)    # 2 s silence ends it
        if t is None:
            break
        beats.append(t)
    for led in leds:
        led.off()
    sleep_ms(500)

    for i, t in enumerate(beats):
        n = i % 3
        leds[n].on()
        move(servos[n], 1800)
        sleep_ms(150)
        move(servos[n], 1200)
        leds[n].off()
        if i + 1 < len(beats):
            gap = ticks_diff(beats[i + 1], t)
            sleep_ms(max(gap - 150, 50))
