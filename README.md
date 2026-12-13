# PhotoTrap-PiZero2W

Camera trap project, built from scratch around a Raspberry Pi Zero 2 W.
It takes day and night photos from motion activation, and allow getting them without removing the SD card.

This project started as a PST (Scientific and Technical Project) during my second year at ESIEA, in a team of 4. I decided to keep a trace of what we did and push it further on my own.

### Why a camera trap ?
We wanted to build something concrete and to add at least one thing that would make it better than what already exists. For a bit of context around this project in my school, it was the first year it was proposed, and we were the only team working on it.

### What it does 
- Takes photos day and night when motion is detected (up to 12m, under 0.5s delay)
- Hosts a local web page to view, download or delete them. (tested with 10GB of photos, displaying them properly)
- Sends notifications by SMS and Discord.
- Stores up to 100GB of photos (purely SD card size dependant).

--- Inserer photos de jour, de nuit, et photo des messages sur discord et du site web, plus tard, screenshot tel ---

### My part
As I am seeking the Embedded Systems major and I was the most enthusiastic about the project, I could choose what I wanted to do : I did the hardware and firmware part. The other members focused on fitting the components in the box and finding a proper way to attach it to a tree for exemple, by addings straps, making holes for the camera, making sure it is waterproof.

### Components
| Component | Role |
| :-------- | :-------- |
| Raspberry Pi Zero 2 W | Main Computer |
| HC-SR501 PIR Sensor | Motion Detection |
| IR Camera with infrared add-on | Day and Night capture |
| GSM Module | SMS Notification, Internet Provider (not used in our version) |
| 10,000 mAh external battery | Power supply |
| USB-A to Micro-USB cable | Powers the Pi from the battery |
| 128 GB SD card | Holds the OS and the photos |
| Push button and latching button | Power on/off and web server on/off |
|Waterproof box, seals, straps | Enclosure and mounting |

### Assembly

