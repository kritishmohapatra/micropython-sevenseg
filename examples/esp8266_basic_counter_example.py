from time import sleep
from sevenseg import SevenSeg

# Pin mapping for segments a-g (NodeMCU GPIO numbers)
# Adjust pins as per your circuit
pins = [5, 4, 2, 14, 12, 13, 3]  # a, b, c, d, e, f, g
dp_pin = 15                       # Optional dot (decimal point) pin

# Initialize SevenSeg object
# Set common_anode=True if you are using a common-anode display
seg = SevenSeg(pins, common_anode=False, dp_pin=dp_pin)

# Main loop: display 0–9 and toggle dot for even numbers
while True:
    for num in range(10):
        seg.show(num)
        seg.dot(num % 2 == 0)  # Turn dot ON for even numbers
        sleep(0.7)
    seg.clear()  # Turn off all segments
    sleep(1)
