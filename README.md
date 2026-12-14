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
flowchart LR
    BAT[Battery] --> PI[Raspberry Pi Zero 2 W]
    PIR[HC-SR501 PIR sensor] -->|GPIO| PI
    CAM[IR camera] --> PI
    BTN[Buttons] -->|GPIO| PI
    PI <--> GSM[GSM module]

### How it works
When powered on, the PhotoTrap launches photo-trap.py, which takes the photos with motion-detection, sends the SMS and posts them on the discord webhook. Pressing the second button starts a Flask server hosting the photo managment page.

flowchart TD
    A([Waiting]) --> B{Motion?}
    B -->|no| A
    B -->|yes| C[Take a photo]
    C --> D[(SD card)]
    D --> E[Notify: Discord / SMS]
    E --> A

If no sim is connected, messages won't be sent. If no internet connection is established, the server will not launch, and the discord webhook post will not work. It is handled so has the programm can still run efficiently without problems. The sms and discord messages are not buffered, they are sent or not, so if there is no connection for an entire week (very usual for a phototrap in a forest case), establishing a new connection will not flood with messages.

To keep the ReadMe simple, the precise description of every components functionment and the code and installation itself is done in the HARDWARE.md and FIRMWARE.md

### Timetable

--- faire un gantt avec mermaid ---
We started the project early on, but we had a long period of getting the project rolling and choosing the components, after that we needed to receive them, by the school bias. We only started working in the project very late, so my work was almost done all at once, in two weeks, the first one early on, where I could experience all the issues I will go over below, and the second week about monthes later, where I figured out a way to solve them and developped the rests of the features. As we took down one of the problems, it was too late to order another component to build the final version, which ended up having us to rethink our feature (further details in the [Challenges](#challenges) section)

### Conclusions

Brief comparison with camera traps on the market

While it is difficult to beat the market photo traps in terms of price with the existence of platforms like AliExpress, we still managed to add some features that aren't present on most of them.
--- tableau market pt vs our pt + stats si on en a ---

### Challenges

I stubled upon multiple difficulties while doing the hardware and firmware setup, that I resolved for most of them, but one, due to a missunderstanding of our GSM Module (details below).

Working without a screen was the main problem, as we purposefully chose Raspberry Pi OS Lite (the Legacy 32-bit version, Bookworm) for being the lowest size and battery consumption os the choice, and not including a desktop display, which would have considerably increased the battery cost. Our only way to connect to the pi (to send python files, get the photos to view them, etc) was through SSH, with the Pi and laptop on the same network. The school Wi-Fi required a login, so the Pi couldn't connect to it so we used a phone hotspot. Back then, we didn't know the hotspot could change the Pi's IP (and that iPhone would hide it), so we had to reinstall the OS, the first times. Our code was saved locally, but reinstalling the OS and the libraries was a waste of time. We later switched to a laptop hotspot, which stayed stable.




