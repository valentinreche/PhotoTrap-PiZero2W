# Change the value of PHONE to your phone number (the one receiving the notifications)
# Change the value of WEBHOOK_URL to one of your server's webhooks, tutorial: https://support.discord.com/hc/en-us/articles/228383668-Intro-to-Webhooks

import RPi.GPIO as GPIO
import time
import os
from datetime import datetime
import subprocess
import requests
import serial

PIR_PIN = 17
SAVE_DIR = "media"

WEBHOOK_URL = "https://discord.com/api/webhooks/XXXX"

PHONE = "+33XXXXXXXXX" 

try:
    gsm = serial.Serial("/dev/serial0", 9600, timeout=1)
except Exception as e:
    gsm = None
    print("GSM module unavailable, SMS disabled:", e)

photo_count = 0
last_sms_time = time.time()

# SMS Block
def send_sms(text):
    if gsm is None:
        return False
    try:
        gsm.reset_input_buffer()
        gsm.write(b'AT+CMGF=1\r')
        time.sleep(1)

        gsm.write(f'AT+CMGS="{PHONE}"\r'.encode())
        time.sleep(1)

        gsm.write(text.encode())
        gsm.write(b"\x1A")

        reply = ""
        deadline = time.time() + 15
        while time.time() < deadline:
            time.sleep(0.5)
            reply += gsm.read(gsm.in_waiting).decode(errors="ignore")
            if "+CMGS" in reply or "ERROR" in reply:
                break

        if "+CMGS" in reply:
            print("SMS sent")
            return True
        print("SMS not sent:", reply.strip())
        return False

    except Exception as e:
        print("SMS error", e)
        return False

# Discord Photo Block
def send_photo(filepath):
    try:
        with open(filepath, "rb") as f:
            files = {"file": (os.path.basename(filepath), f)}
            data = {"content": "Motion detected"}

            r = requests.post(WEBHOOK_URL, data=data, files=files, timeout=10)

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
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
            filename = f"{SAVE_DIR}/img_{timestamp}.jpg"

            # Below are the main arguments of the camera. They might need changes regarding the camera you are using, the exposure, etc.
            subprocess.run([
                "rpicam-still",
                "-o", filename,
                "-n", # no preview window
                "-t", "1", # minimal delay before the capture (the potentiometer of the HC-SR501 puts the minimal time a 2sec anyways)
                "--immediate", # capture as soon as the camera starts
                "--width", "1920", # output image width
                "--height", "1080", # output image height
                "--shutter", "10000", # exposure time in microseconds (higher = brighter, more motion blur)
                "--gain", "1.5", # signal amplification (higher = brighter, more noise)
                "--quality", "95" # JPEG quality (95 is close to 100 for a much smaller file size)
            ])

            photo_count += 1

            print(f"Photo: {filename} ({photo_count})")

            send_photo(filename)

            while GPIO.input(PIR_PIN):
                time.sleep(0.05)


        # SMS every X amount of time
        if time.time() - last_sms_time >= 600 : # 10 minutes here (for jury demo, change its value for a real-world use)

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
