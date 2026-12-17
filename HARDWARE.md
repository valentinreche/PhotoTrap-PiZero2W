# PhotoTrap-PiZero2W - Hardware
This is a complete installation guide, if you want to do it on your own. 

## 1. Components

| Component | Role | Image |
| --- | --- | --- |
| Raspberry Pi Zero 2 W | Main Computer | <img src="images/Raspberry Pi Zero 2 W.png" width="120"> |
| HC-SR501 PIR Sensor | Motion Detection | <img src="images/HC-SR501 PIR Sensor.png" width="120"> |
| OV5647 5MP Raspberry Pi Camera Module with IR add-on | Image Capture | <img src="images/OV5647 5MP Raspberry Pi Camera Module.png" width="120"> |
| SIM800C GSM Module Hat | SMS (SIM800C is 2G only: no pratical internet) | <img src="images/SIM800C GSM Module Hat.png" width="120"> |
| Momentary Pigtail Button with built-in LED| Web server On/Off | <img src="images/Momentary Pigtail Button.png" width="120"> |
| Latching Pigtail Button | Power On/Off | <img src="images/Latch Pigtail Button.png" width="120"> |
| 50,000 mAh battery | Power Source | <img src="images/50000mAh Battery.png" width="120"> |
| 128 GB microSD card | OS and photo storage | <img src="images/128GB SD Card.png" width="120"> |
| CSI ribbon cable (22-pin to 15-pin) | Connect the camera and the Pi together | <img src="images/CSI Cable 22 to 15.png" width="120"> |
| USB-A to Micro-USB cable | Connect the Pi to the alimentation source | <img src="images/UsbA to Micro Usb.png" width="120"> |
| Waterproof box, seals, straps | Enclosure of all the components | <img src="images/Waterproof Electronic Box.png" width="120"> |
| Dupont Cables | Linking the components together (mostly the sensor and the Pi) | <img src="images/Dupont Cables.png" width="120"> |

The photos on the table don't always represent the exact version used in the project, but always a very similar one.

> Below are the steps on how to configure the Pi like I did, but it's not bound to a single OS or a single code version. The choices are made to fit an optimal functioning state, by taking away what is useless (like a desktop interface on the OS)

## 2. Wiring

The pin numbers below are the Raspberry Pi's 40-pin header
| Component wire | Raspberry Pi | Physical pin |
| --- | --- | --- |
| PIR VCC | 5V | 2 |
| PIR GND | GND | 6 |
| PIR OUT | GPIO17 | 11 |
| Momentary button, switch wire 1 | GPIO27 | 13 |
| Momentary button, switch wire 2 | GND | 14 |
| Momentary button, LED (+) | GPIO26 | 37 |
| Momentary button, LED (-) | GND | 39 |

The momentary pigtail button has four wires: two for the switch and two for its built-in LED, so you have to check which pair is which.
The latching pigtail button acts as the main power switch, it is soldered in series on the +5V wire of the USB-A to Micro-USB cable. Insulating the joints with heat-shrink tubing is very important.  
The GSM Module is a Hat stacked on top of the PI, so it takes all the pin spots. For that, just solder the other cables directly under the Pi.

## 3. Installing Raspberry Pi OS

1. Using Raspberry Pi Imager, flash the SD card by choosing Raspberry Pi Zero 2 W and Raspberry Pi OS (Legacy, 32-bit) Lite (Bookworm). 
2. In the settings, enable SSH, set hostname, username, password and a Wi-Fi connection or Hotspot connection.
3. Insert the flashed SD card in the Pi, and connect your PC to the same network as the Pi.

```bash
ssh <user>@<pi-ip-address>
```

This is why selecting a proper Wi-Fi or Hotspot is important. The connection will be done with SSH, thus needing to know the Pi's IP.

The following commands are used to prepare the system, and install the required libraries.

```bash
sudo apt update
sudo apt install -y python3-flask python3-requests python3-serial python3-rpi.gpio
```

For the GSM module, enable the serial port: `sudo raspi-config`, then Interface Options > Serial Port. Answer **No** to the login shell and **Yes** to the serial hardware, then reboot.

The three following commands are some very used commands for debugging camera and to import files from desktop to Pi.

Testing the camera: 
```bash
rpicam-still -o test.jpg
```

Create a folder on the Pi 
```bash
mkdir ~/phototrap
```

Sending files from computer:
```bash
scp -r phototrap.py phototrap-server.py phototrap-button.py templates <user>@<pi-ip-address>:/home/<user>/phototrap/
```

These are the three files used for the PhotoTrap's Firmware.
- [phototrap.py](code/phototrap.py)
- [phototrap-server.py](code/phototrap-server.py)
- [phototrap-button.py](code/phototrap-button.py)

The [index.html](code/index.html) and [trash.html](code/trash.html) files are the templates for the server

The last thing left to do is to make the files start automatically at boot.

Create `/etc/systemd/system/phototrap.service`:

```ini
[Unit]
Description=Photo trap capture

[Service]
User=<user>
WorkingDirectory=/home/<user>/phototrap
ExecStart=/usr/bin/python3 phototrap.py

Restart=on-failure
RestartSec=5

[Install]
WantedBy=multi-user.target
```
In the file above, replace '<user>' with user name, in User= and WorkingDirectory=
Do the same for phototrap-server.py and phototrap-button.py, by just replacing the names inside the service, and for the service name. For button service, change User=root.  
phototrap.service and phototrap-button.service start at boot. phototrap-server.service is started and stopped with the button, and the button's LED shows its state.

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now phototrap.service phototrap-button.service
```

> The server's web page is accessible at `http://<pi-ip-address>:8001`.



