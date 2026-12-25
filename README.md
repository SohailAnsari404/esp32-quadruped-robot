# 12-DOF ESP32 Quadruped Robot

A four-legged robot with 12 servos, controlled from a web page over the ESP32's own Wi-Fi. Built on existing open-source designs, with my own chassis changes and power circuit.

![12-DOF quadruped robot](media/photo.jpg)

**[▶ Watch it walk](media/video.mp4)**

## What I did
- Printed the open-source leg and body design in PETG on a Bambu Lab A1 Mini
- Redesigned the main chassis that holds the electronics, using Onshape
- Built the power and wiring circuit on perfboard
- Set up the firmware for my robot and added serial commands to switch between Wi-Fi AP and client mode

## How it works
```
Phone or laptop browser
        ↓  Wi-Fi (AP mode), WebSocket
ESP32: gait planning and inverse kinematics
        ↓  I2C
PCA9685 servo driver
        ↓  PWM
12 × MG90S servos (3 per leg)
```

## Power
| Rail | Converter | Supplies |
|---|---|---|
| Servos, 6 V | 10 A buck converter | 12 × MG90S |
| Logic, 5 V | Mini360 buck converter | ESP32 |

Both are fed from a 2S 1000 mAh LiPo. The servos get their own converter because a 2S pack (up to 8.4 V) is too high for them and they draw far more current than the logic.

## Components
- ESP32 WROOM-32 DevKit V1
- PCA9685 16-channel servo driver
- 12 × MG90S servos
- 8 × bearings (8 × 12 × 2.5 mm) for the hip joints
- 2S 1000 mAh LiPo
- 10 A buck converter and Mini360 buck converter
- Perfboard and 3D-printed PETG parts

## Repository layout
- [`code`](code) – firmware and web interface (PlatformIO)
- [`CAD`](CAD) – printable parts and calibration tools
- [`media`](media) – photo and video

## Credits
This project builds on the work of others:
- Mechanical design: [SovGVD/esp32-small-robot-dog-hardware](https://github.com/SovGVD/esp32-small-robot-dog-hardware) (MIT licence)
- Original firmware: [SovGVD/esp32-robot-dog-code](https://github.com/SovGVD/esp32-robot-dog-code)
- Updated firmware used here: [jaysonragasa/esp32_robot_dog_new](https://github.com/jaysonragasa/esp32_robot_dog_new) by Jayson Ragasa (MIT licence). It provides the inverse kinematics, gaits, web interface and build fixes.

---
Built by **Sohail**
