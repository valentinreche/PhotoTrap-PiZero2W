# PhotoTrap-PiZero2W

Camera trap project, built from scratch around a Raspberry Pi Zero 2 W.
It takes day and night photos from motion activation, and allow getting them without removing the SD card.

> Work in progress: some photos and details will be added soon.

## Features

- Motion triggered photos, day and night (PIR sensor and infrared camera).
- Local web page to view, download, delete and restore photos.
- Each photo posted to Discord if internet connection available.
- SMS report with the number of photos every 10 minutes (SIM card required)
- Storage limited only by the SD card size (the local web page is working succesfully with 2000+ photos)

> Add photo of dog and garden + other true photos from the forest from Huisserie 

## Context

This project started as a PST (Scientific and Technical Project) during my second year at ESIEA, in a team of 4. I decided to keep a trace of what we did and push it further on my own. The ultimate goal was to build a camera trap from scratch, with at least one features that stands out. It was the first year the school proposed this subject, and we were the only team on it.

My role was doing the hardware and firmware (wiring, photo capture, notification, web server). My teammates handled the enclosure : fitting the components, making the camera opening, waterproofing and tree straps.

I am now keeping a trace of the project here, planning to push it further on my own when free from other projects.

## How it works

Three Python scripts run as system services

| Script | Role |
|---|---|
| `piege-photo.py` | Motion detection, capture, Discord and SMS |
| `piege-photo-server.py` | Web page to manage the photos |
| `piege-photo-bouton.py` | Starts and stops the services with a button, with an LED as indicator |

```mermaid
flowchart LR
    BAT[Battery] --> PI[Raspberry Pi Zero 2 W]
    PIR[PIR sensor] --> PI
    CAM[IR camera] --> PI
    BTN[Button] --> PI
    PI --> LED[LED]
    PI --> SD[(SD card)]
    PI --> DIS[Discord]
    PI <--> GSM[GSM module] --> SMS[SMS]
    SD --> WEB[Flask web page]
```

When powered on by pressing the latch button, the PhotoTrap launches python programs automatically, which does the taking photos with motion-detection, sending the SMS and posting them on the discord webhook. Pressing the second button starts a Flask server hosting the photo managment page.

A missing SIM card or internet connection does not stop the capture: the message is simply not delivered. Messages are not buffered, so reconnecting after a week in a forest does not flood the message channels.

[HARDWARE.md](HARDWARE.md) is a complete tutorial and explanation of the components and firmware parts, if you want an in-details description of the project, or if you want to make it by yourself.

## Challenges

**Working without a screen.** We chose Raspberry Pi OS Lite (Legacy, 32-bit, Bookworm) for it's small size and low power use, with no desktop. The only way to connect to the Pi was SSH, on the same network as the laptop (to retrieve photos when server wasn't created, or to upload some code with SCP). The school Wi-Fi required a login, so we used a phone hotspot. We didn't know the Pi's IP address could change (and that an iPhone would not show it), and ended up reinstalling the OS several times. Our code was saved locally, but it was a waster of time. A laptop hotspot solved it.

> Link SCP to the HARDWARE.md part

** Choosing the GSM module. ** It was our first time using one, and we assumed they were all similar. When ordering the GSM module, we did not think about having the need of an internet connection, so the one we chose only supports 2G, which is not enough to give remote access to the web page obviously, so the photos are only reachable from the local network. Sending the photos to an online service over 2G would have been too slow and unreliable, especially as 2G is being phased out in France. By the time we understood this, it was too late for us to order another module, so we rethought the feature.

> Gantt figure on my other pc

## Limitation and potential upgrades

- **Security.** The web page has no authentification, nor encryption of data, nor anything else. We prioritised the embedded side, as it is the objective of the project, and the major I'm aiming. (The web page design is by Claude, that's also something I would like to readjust, even if I'm no web developper).
- **Photo sorting.** This is actually something that was thought from the beginning. An animal sitting still can produce multiples near identic photos, while only one or two are sufficient. An algorithm could group them or remove them based on a setting page for example. The algorithm could also just sort the photos by subject took, or if no animal is being taken on the photo. I tried an existing detection model on a few images, it detects animals but does not name them properly. It is not part of the device yet.
- **Remote server start.** SMS or LoRa systems could be created, rather than walking up to the trap to press the button.
- **Application.** Putting every features under a unique application could be better than having just raw sms and discord notification. Up to that could be added some settings like starting the server from a distance (just like above), displaying the phototrap's battery or storage fill-up percentage.
> Add photo of the hitboxes

## Conclusions

Presented at the school's public exhibition, the project got a 17/20 from the jury, 3rd place out of about 12 teams, and an official project award.

## More

>This project is licensed under the MIT License. See LICENSE for details. Generative AI was used as I said for the Web page. I didn't want to spend much time over a web page, when it is not the main purpose of our project.
