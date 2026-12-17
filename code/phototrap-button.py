import RPi.GPIO as GPIO
import time
import os

BUTTON_PIN = 27
LED_PIN = 26

SERVICES = [
    "phototrap-server.service"
]

GPIO.setmode(GPIO.BCM)
GPIO.setup(BUTTON_PIN, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(LED_PIN, GPIO.OUT)

state = False

def set_led(state):
    GPIO.output(LED_PIN, GPIO.HIGH if state else GPIO.LOW)

def start_services():
    for s in SERVICES:
        os.system(f"sudo systemctl start {s}")

def stop_services():
    for s in SERVICES:
        os.system(f"sudo systemctl stop {s}")

set_led(False)

stop_services()

try:
    while True:
        if GPIO.input(BUTTON_PIN) == GPIO.LOW:
            state = not state

            if state:
                print("ON")
                start_services()
                set_led(True)
            else:
                print("OFF")
                stop_services()
                set_led(False)

            while GPIO.input(BUTTON_PIN) == GPIO.LOW:
                time.sleep(0.01)

            time.sleep(0.05)

        time.sleep(0.01)

except KeyboardInterrupt:
    print("\nStop")
    GPIO.cleanup()

