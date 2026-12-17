
from gpiozero import LED, Device
from gpiozero.pins.mock import MockFactory

# 1. Initialize simulated Raspberry Pi GPIO
Device.pin_factory = MockFactory()

# 2. Create an LED connected to GPIO pin 17
led = LED(17)

print("Smart Navigation Cane - GPIO Test")

ledon = 0
ledoff = 1

if ledon == 1:
    led.on()
    print("LED is ON:", led.value)
elif ledoff == 1:
    led.off()
    print("LED is OFF:", led.value)

print("GPIO simulation successful!")
