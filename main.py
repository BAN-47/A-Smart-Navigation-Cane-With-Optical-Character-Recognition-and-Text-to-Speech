from gpiozero import LED
from gpiozero.pins.mock import MockFactory
from gpiozero import Device

# Simulate Raspberry Pi GPIO
Device.pin_factory = MockFactory()

led = LED(17)

led.on()
print("LED is ON:", led.value)

led.off()
print("LED is OFF:", led.value)