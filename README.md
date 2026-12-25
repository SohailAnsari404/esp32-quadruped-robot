# 🐕 Custom 12-DOF ESP32 Quadruped Robot

A 12-degree-of-freedom quadruped robot controlled via a local web interface. This project is a modernized and mechanically optimized adaptation of an open-source design, featuring custom power management and AI-assisted code refactoring.

## 📸 Project Showcase
*(Note: Drag and drop photos of your quadruped, the custom chassis, or the perfboard power circuit here!)*
![Quadruped Robot](media/photo.jpg)

## 🛠️ Components Used

### Main Control & Actuation
- **Microcontroller:** ESP32 WROOM-32 DevKit V1
- **Servos:** 12x MG90S Micro Servos
- **Mechanical Hardware:** 8x (8×12×2.5mm) ball bearings for smooth hip joint movement

### Power Management (Custom Perfboard Circuit)
- **Main Battery:** 2S 1000mAh LiPo Battery (~7.4V - 8.4V)
- **Servo Power Rail:** 10A Buck Converter (steps down 2S LiPo to a safe, stable 6V, protecting the MG90S servos from overvoltage)
- **Logic Power Rail:** Mini360 Buck Converter (provides a clean, isolated 5V supply to the ESP32 and control circuitry)
- **Prototyping:** Custom perfboard layout, hand-soldered for compact integration inside the main chassis

### Mechanical & Manufacturing
- **CAD Software:** Onshape (Used to redesign and optimize the main electronics chassis)
- **Manufacturing:** 3D printed structural parts in PETG using Bambu Lab A1 Mini
## 🔌 Custom Power Management Circuit
A critical modification from the original design to ensure component safety and reliability:
- **Servo Power:** Dedicated 10A Buck Converter stepping down the 2S LiPo voltage to a safe, stable 6V (MG90S maximum rating).
- **Logic Power:** Separate Mini360 Buck Converter providing a clean 5V supply to the ESP32 and control circuitry.
- **Assembly:** Custom-designed and hand-soldered on perfboard for compact integration within the main chassis.

## 🛠️ Mechanical & Software Modifications
- **CAD Redesign:** Recreated the main electronics chassis in **Onshape CAD** to improve component placement, wire management, and structural integrity before 3D printing on a Bambu Lab A1 Mini.
- **Code Modernization:** The original open-source firmware relied on deprecated libraries. I successfully refactored the legacy C++ code and updated dependencies using AI-assisted debugging to ensure compatibility with current ESP32 core versions.
- **Control Interface:** The robot creates its own Wi-Fi Access Point (AP Mode), allowing control via a responsive web interface from any smartphone or laptop.

## 📚 Credits & Original Sources
This project is heavily inspired by and adapted from the excellent open-source work by SovGVD:
- **Original Hardware & Code Base:** [SovGVD/esp32-small-robot-dog-hardware](https://github.com/SovGVD/esp32-small-robot-dog-hardware)

## 📚 Lessons Learned
- Learned the critical importance of isolated power rails in robotics (separating high-current servo power from sensitive microcontroller logic).
- Gained practical experience in reverse-engineering and modernizing legacy open-source firmware.
- Improved my CAD skills by adapting existing designs for better manufacturability and assembly.

---
*Built by Sohail | [Link to your LinkedIn]*
