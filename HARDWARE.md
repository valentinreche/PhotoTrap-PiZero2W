# PhotoTrap-PiZero2W - HardWare
This is a complete guide on installation, if you want to do it on your own. 

## 1. Component Role

| Component | Role | Image |
| --- | --- | --- |
| Raspberry Pi Zero 2 W | Main Computer | <img src="images/Raspberry Pi Zero 2 W.png" width="120"> |
| HC-SR501 PIR Sensor | Motion Detection | <img src="images/HC-SR501 PIR Sensor.png" width="120"> |
| OV5647 5MP Raspberry Pi Camera Module with IR add-on | Image Capture | <img src="images/OV5647 5MP Raspberry Pi Camera Module.png" width="120"> |
| SIM800C GSM Module Hat | SMS (also Internet if not SIM800C) | <img src="images/SIM800C GSM Module Hat.png" width="120"> |
| Momentary Pigtail Button | Web server On/Off | <img src="images/Momentary Pigtail Button.png" width="120"> |
| Latching Pigtail Button | Power On/Off | <img src="images/Latch Pigtail Button.png" width="120"> |
| 50,000 mAh battery | Power Alimentation | <img src="images/50000mAh Battery.png" width="120"> |
| 128 GB microSD card | OS and photo storage | <img src="images/128GB SD Card.png" width="120"> |
| CSI Cable 22 to 15 | Connect the camera and the Pi together | <img src="images/CSI Cable 22 to 15.png" width="120"> |
| USB-A to Micro-USB cable | Connect the Pi to the alimentation source | <img src="images/UsbA to Micro Usb.png" width="120"> |
| Waterproof box, seals, straps | Enclosure of all the components | <img src="images/Waterproof Electronic Box.png" width="120"> |
| Dupont Cables | Linking the components together (mostly the sensor and the Pi) | <img src="images/Dupont Cables.png" width="120"> |

The photos in the tab doesn't always represent the exact version used in the project, but all the time, a very similar, fitting one.

> Below are the steps on how to configure the Pi like I did, but it's not bound to a single OS are a single code version,. The choices are made to fit an optimal functionning state, by taking away what is useless (like a desktop interface on the OS)

## 2. Installing Raspberry Pi OS

1. Using Raspberry Pi Imager, flash the SD card by choosing Raspbery Pi Zero 2 W and Raspberry Pi OS (Legacy, 32-bit) Lite (Bookworm). 
2. In the settings, enable SSH, set hostname, username, password and a Wi-Fi connexion or Hotspot connexion.
3. Insert the flash SD card in the Pi, and connect your PC to the same network as the Pi.

```bash
ssh <user>@<pi-ip-address>
```

This is why selecting a proper Wi-Fi or Hotspot is important. The connexion will be done with SSH, thus needing to know the Pi's IP.

The following commands are used to prepare the system, and install the required libraries.

```bash
sudo apt update
sudo apt install -y python3-flask python3-requests python3-serial python3-rpi.gpio
```

For the GSM module, enable the serial port: `sudo raspi-config`, then Interface Options > Serial Port. Answer **No** to the login shell and **Yes** to the serial hardware, then reboot.

The two following commands are some very used commands for debugging camera and to import files from desktop to Pi.

Testing the camera : 
```bash
rpicam-still -o test.jpg
```

Sending files from computer :
```bash
scp -r phototrap.py phototrap-server.py phototrap-button.py templates <user>@<pi-ip-address>:/home/<user>/phototrap/
```

Create a folder on the Pi 
```bash
mkdir ~/phototrap
```

Theses are the three files used for the PhotoTrap's Firmware.
[phototrap.py](code/phototrap.py)
[phototrap-server.py](code/phototrap-server.py)
[phototrap-button.py](code/phototrap-button.py)

The last thing left to do is to make the files execute instantly when the Pi is turned On.

Create `/etc/systemd/system/phototrap.service`:

```ini
[Unit]
Description=Photo trap capture

[Service]
User=<user>
WorkingDirectory=/home/<user>/phototrap
ExecStart=/usr/bin/python3 phototrap.py

[Install]
WantedBy=multi-user.target
```
On the code above, replace <user> by your user name, in User= and WorkingDirectory =
Do the same for phototrap-server.py and phototrap-button.py, by just replacing the names inside the service, and for the service name. For button service, change User=root
Only phototrap-button.service is enabled at boot. When the Pi powers on, phototrap.service and phototrap-server.service stay stopped until you press the button on GPIO 27.

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now phototrap-button.service
```

> The server's web page is accessible at `http://<pi-ip-address>:8001`.



