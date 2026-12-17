# Change the value of PHONE to your phone number (the one receiving the notifications)
# Change the value of WEBHOOK_URL to one of your server's webhook, tutorial : https://support.discord.com/hc/en-us/articles/228383668-Intro-to-Webhooks

import RPi.GPIO as GPIO
import time
import os
from datetime import datetime
import subprocess
import requests
import serial

PIR_PIN = 17
COOLDOWN = 0.5 # Change this for photo cooldown with care, the pi and the camera needs time to process the photo and save it
SAVE_DIR = "media"

WEBHOOK_URL = "https://discord.com/api/webhooks/XXXX"

PHONE = "+33XXXXXXXXX" 

gsm = serial.Serial("/dev/serial0", 9600, timeout=1)

photo_count = 0
last_trigger = 0
last_sms_time = time.time()

# SMS Photo Block
def send_sms(text):
    try:
        gsm.write(b'AT+CMGF=1\r')
        time.sleep(1)

        gsm.write(f'AT+CMGS="{PHONE}"\r'.encode())
        time.sleep(1)

        gsm.write(text.encode())
        gsm.write(b"\x1A")

        time.sleep(5)
        print("SMS sent")

    except Exception as e:
        print("SMS error", e)

# Discord Photo Block
def send_photo(filepath):
    try:
        with open(filepath, "rb") as f:
            files = {"file": (os.path.basename(filepath), f)}
            data = {"content": "Motion detected"}

            r = requests.post(WEBHOOK_URL, data=data, files=files)

            if r.status_code in [200, 204]:
                print("Discord sent")
            else:
                print("Discord error", r.status_code)

    except Exception as e:
        print("Send error", e)


GPIO.setmode(GPIO.BCM)
GPIO.setup(PIR_PIN, GPIO.IN)

print("Starting system ...")

time.sleep(15)

while GPIO.input(PIR_PIN):
    time.sleep(0.1)

print("System ready")

os.makedirs(SAVE_DIR, exist_ok=True)

try:
    while True:

        # Photo Taking Block
        if GPIO.input(PIR_PIN):
            now = time.time()

            if now - last_trigger > COOLDOWN:
                last_trigger = now

                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
                filename = f"{SAVE_DIR}/img_{timestamp}.jpg"

                # Below are the main arguments of the camera. They might need changes regarding the camera you are using, the exposure ...
                subprocess.run([
                    "rpicam-still",
                    "-o", filename,
                    "--width", "1920", # Output image width
                    "--height", "1080", # Output image height
                    "--shutter", "10000", # Exposure time in microsecconds (high = brighter and more motion blur, lower = darker and sharper)
                    "--gain", "1.5", # Signal amplification multiplier (for light level too) (higher = brighter image with more noise)
                    "--quality", "95" # JPEG Compression qauality (higher = better details and larger file size). I chose 95 due to it being very close to 100 in quality, but alot less in file size.
                ])

                photo_count += 1

                print(f"Photo: {filename} ({photo_count})")

                send_photo(filename)

                while GPIO.input(PIR_PIN):
                    time.sleep(0.05)


        # SMS every X amout of time
        if time.time() - last_sms_time >= 600 : # 10 minutes here (for jury demonstration purpose, change it's value for a real life application)

            message = f"{photo_count} photos taken since last report"

            send_sms(message)

            photo_count = 0
            last_sms_time = time.time()

        time.sleep(0.05)


except KeyboardInterrupt:
    print("\nStopping...")

finally:
    GPIO.cleanup()
    print("Clean Exit")
