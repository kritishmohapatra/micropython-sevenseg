from sevenseg import SevenSeg
import time

# Example wiring: segments a–g → GPIO 13–19, dot → GPIO 21
pins = [13, 14, 15, 16, 17, 18, 19]
dp_pin = 21

display = SevenSeg(pins, common_anode=False, dp_pin=dp_pin)

while True:
    for i in range(10):
        display.show(i)
        display.dot(i % 2 == 0)  # blink dot on even numbers
        time.sleep(1)
    display.clear()
    time.sleep(1)

