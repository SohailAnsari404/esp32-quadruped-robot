def get_backmatter():
    return r"""
# REFERENCES {.unnumbered}

1. M. H. Raibert, *Legged Robots That Balance*, Cambridge, MA, USA: MIT Press, 1986.
2. M. H. Raibert, M. Chepponis, and H. B. Brown, "Running on four legs as though they were one," *IEEE Journal of Robotics and Automation*, vol. 2, no. 2, pp. 70–82, Jun. 1986.
3. M. Buehler, R. Playter, and M. Raibert, "Robots on the run: BigDog and beyond," *Proc. IEEE International Conference on Robotics and Automation (ICRA)*, pp. 1–4, 2005.
4. S. Seok, A. Wang, M. Y. Chuah, D. Otten, J. Lang, and S. Kim, "Design principles for energy-efficient legged locomotion and implementation on the MIT Cheetah robot," *IEEE/ASME Transactions on Mechatronics*, vol. 20, no. 3, pp. 1117–1129, Jun. 2015.
5. B. Katz, J. Di Carlo, and S. Kim, "Mini Cheetah: A platform for pushing the limits of dynamic quadruped control," *IEEE International Conference on Robotics and Automation (ICRA)*, Montreal, QC, Canada, 2019, pp. 6295–6301.
6. M. Hutter, C. Gehring, D. Jud, A. Lauber, C. D. Bellicoso, V. Tsounis, J. Hwangbo, K. Bodie, P. Fankhauser, M. Bloesch, R. Diethelm, S. Bachmann, A. Melzer, and M. Hoepflinger, "ANYmal - a highly mobile and dynamic quadrupedal robot," *IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS)*, Daejeon, Korea, 2016, pp. 38–44.
7. N. Kau, A. Schultz, N. Ferrante, and P. Slade, "Stanford Doggo: An open-source, agile, and affordable quadruped robot," *Proc. IEEE International Conference on Robotics and Automation (ICRA)*, Montreal, Canada, 2019, pp. 9830–9836.
8. G. Devyatkin (SovGVD), "ESP32 Robot Dog Code and Kinematic Architecture," Open-Source Git Repository, 2020–2021. [Online]. Available: https://github.com/SovGVD/esp32-robot-dog-code
9. R. Li, "Petoi Bittle: A palm-sized, open-source bionic robot dog," Petoi Documentation and Technical Whitepaper, 2020. [Online]. Available: https://www.petoi.com/
10. J. Craig, *Introduction to Robotics: Mechanics and Control*, 3rd ed., Upper Saddle River, NJ, USA: Pearson Prentice Hall, 2005.
11. R. M. Murray, Z. Li, and S. S. Sastry, *A Mathematical Introduction to Robotic Manipulation*, Boca Raton, FL, USA: CRC Press, 1994.
12. S. R. Buss, "Introduction to inverse kinematics with Jacobian transpose, pseudoinverse and damped least squares methods," *IEEE Journal of Robotics and Automation*, vol. 17, no. 1–19, p. 16, 2004.
13. R. B. McGhee and A. A. Frank, "On the stability properties of quadruped creeping gaits," *Mathematical Biosciences*, vol. 3, pp. 331–351, 1968.
14. S. Hirose, *A Study of Design and Control of a Quadruped Walking Vehicle*, Tokyo Institute of Technology, Tokyo, Japan, 1984.
15. D. E. Orin and F. T. Cheng, "Efficient computation of the Jacobian for robot manipulators," *The International Journal of Robotics Research*, vol. 5, no. 2, pp. 86–97, 1986.
16. Espressif Systems, "ESP32 Technical Reference Manual (Version 4.9)," Espressif Systems Documentation, Shanghai, China, 2023.
17. Espressif Systems, "ESP-IDF Programming Guide: FreeRTOS Architecture and Dual-Core Scheduling," 2023. [Online]. Available: https://docs.espressif.com/projects/esp-idf/
18. NXP Semiconductors, "PCA9685: 16-channel, 12-bit PWM Fm+ I2C-bus LED Controller Datasheet (Rev. 4)," Eindhoven, Netherlands, 2015.
19. Adafruit Industries, "Adafruit PCA9685 16-Channel 12-Bit PWM/Servo Driver Breakout Guide," Adafruit Learning System, New York, NY, USA, 2021.
20. TowerPro, "MG90S Micro Metal Gear High-Torque Servo Motor Specification Sheet," Taiwan, 2018.
21. Monolithic Power Systems (MPS), "MP2307: 3A, 23V, 340kHz Synchronous Rectified Step-Down Converter Datasheet," San Jose, CA, USA, 2019.
22. InvenSense Inc., "MPU-6000 and MPU-6050 Product Specification and Register Map (Revision 4.2)," Sunnyvale, CA, USA, 2013.
23. I. Fette and A. Melnikov, "The WebSocket Protocol," Internet Engineering Task Force (IETF) RFC 6455, Dec. 2011. [Online]. Available: https://tools.ietf.org/html/rfc6455
24. H. Me-No-Dev, "ESPAsyncWebServer: Asynchronous HTTP and WebSocket Server for ESP32," GitHub Repository, 2022. [Online]. Available: https://github.com/me-no-dev/ESPAsyncWebServer
25. P. Fankhauser, C. D. Bellicoso, C. Gehring, R. Bloesch, and M. Hutter, "Free gait - an architecture for the versatile control of legged robots," *IEEE Robotics and Automation Letters*, vol. 1, no. 2, pp. 655–662, Jul. 2016.
26. M. Vukobratovic and B. Borovac, "Zero-moment point - thirty five years of its life," *International Journal of Humanoid Robotics*, vol. 1, no. 1, pp. 157–173, 2004.
27. S. Kajita, F. Kanehiro, K. Kaneko, K. Fujiwara, K. Harada, K. Yokoi, and H. Hirukawa, "Biped walking pattern generation by using preview control of zero-moment point," *Proc. IEEE International Conference on Robotics and Automation (ICRA)*, Taipei, Taiwan, 2003, pp. 1620–1626.
28. PlatformIO, "PlatformIO Core (CLI) Documentation and Build Engine," PlatformIO Foundation, 2023. [Online]. Available: https://docs.platformio.org/
29. C. D. Bellicoso, C. Gehring, J. Hwangbo, P. Fankhauser, and M. Hutter, "Perception-less terrain adaptation through whole body control and hierarchical optimization," *IEEE Robotics and Automation Letters*, vol. 3, no. 2, pp. 680–687, Apr. 2018.
30. J. Ragasa, "ESP32 Robot Dog Modernized Repository: Power and Build Pipeline Revision," Git Repository, 2026.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# APPENDIX A: PINOUT MAPPING AND INTERCONNECTION MATRIX {.unnumbered}

Table 11 provides the complete master electrical interconnection matrix of the quadruped robot dog, detailing pin assignments across the ESP32 microcontroller, PCA9685 PWM driver, power converter, OLED display, and all twelve servomotors.

**Table 11: Master Electrical Wiring and Pinout Matrix**

| Source Component | Source Pin Identifier | Target Component | Target Pin Identifier | Signal Type / Function | Operating Voltage / Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Li-Po Battery** | Positive Output ($+$) | 300W DC-DC Buck | Input Positive (`IN+`) | Raw DC Battery Power | 7.4V (2S) to 11.1V (3S) nominal |
| **Li-Po Battery** | Negative Output ($-$) | 300W DC-DC Buck | Input Negative (`IN-`) | Battery Ground Return | Common Ground Node |
| **300W DC-DC Buck** | Output Positive (`OUT+`) | PCA9685 Driver | Servo Power Screw (`V+`) | High-Current Servo Rail | **5.50V DC (20A Peak Capability)** |
| **300W DC-DC Buck** | Output Positive (`OUT+`) | ESP32 DevKit V1 | Power Input (`5V`/`VIN`) | Logic Supply Input | Powered via ESP32 Onboard LDO |
| **300W DC-DC Buck** | Output Negative (`OUT-`) | Common Ground Bus | System Ground Bus | Primary Common Ground | Star Ground Reference |
| **ESP32 DevKit V1** | Digital Ground (`GND`) | Common Ground Bus | System Ground Bus | Digital Logic Ground | Tied to Buck `OUT-` |
| **ESP32 DevKit V1** | 3.3V Output (`3V3`) | SSD1306 OLED | Power Supply (`VCC`) | Clean 3.3V Logic Supply | Max 50 mA draw |
| **ESP32 DevKit V1** | 3.3V Output (`3V3`) | PCA9685 Driver | Logic Power (`VCC`) | Logic Power Supply | Low current (<10 mA) |
| **ESP32 DevKit V1** | GPIO 21 | PCA9685 & OLED | I2C Data (`SDA`) | Bidirectional I2C Data | 400 kHz Fast Mode (Hardware Pull-ups) |
| **ESP32 DevKit V1** | GPIO 22 | PCA9685 & OLED | I2C Clock (`SCL`) | I2C Clock Synchronous | 400 kHz Fast Mode (Hardware Pull-ups) |
| **PCA9685 Driver** | PWM Channel 0 | Left-Front Leg | Servo 1 Signal (Orange) | Hip Abduction ($\alpha$) | $600 - 2400\,\mu\text{s}$ Pulse Width |
| **PCA9685 Driver** | PWM Channel 1 | Left-Front Leg | Servo 2 Signal (Orange) | Hip Pitch / Femur ($\beta$) | $600 - 2400\,\mu\text{s}$ Pulse Width |
| **PCA9685 Driver** | PWM Channel 2 | Left-Front Leg | Servo 3 Signal (Orange) | Knee Pitch / Tibia ($\gamma$) | $600 - 2400\,\mu\text{s}$ Pulse Width |
| **PCA9685 Driver** | PWM Channel 4 | Right-Front Leg | Servo 1 Signal (Orange) | Hip Abduction ($\alpha$) | $600 - 2400\,\mu\text{s}$ Pulse Width |
| **PCA9685 Driver** | PWM Channel 5 | Right-Front Leg | Servo 2 Signal (Orange) | Hip Pitch / Femur ($\beta$) | $600 - 2400\,\mu\text{s}$ Pulse Width |
| **PCA9685 Driver** | PWM Channel 6 | Right-Front Leg | Servo 3 Signal (Orange) | Knee Pitch / Tibia ($\gamma$) | $600 - 2400\,\mu\text{s}$ Pulse Width |
| **PCA9685 Driver** | PWM Channel 8 | Left-Hind Leg | Servo 1 Signal (Orange) | Hip Abduction ($\alpha$) | $600 - 2400\,\mu\text{s}$ Pulse Width |
| **PCA9685 Driver** | PWM Channel 9 | Left-Hind Leg | Servo 2 Signal (Orange) | Hip Pitch / Femur ($\beta$) | $600 - 2400\,\mu\text{s}$ Pulse Width |
| **PCA9685 Driver** | PWM Channel 10 | Left-Hind Leg | Servo 3 Signal (Orange) | Knee Pitch / Tibia ($\gamma$) | $600 - 2400\,\mu\text{s}$ Pulse Width |
| **PCA9685 Driver** | PWM Channel 12 | Right-Hind Leg | Servo 1 Signal (Orange) | Hip Abduction ($\alpha$) | $600 - 2400\,\mu\text{s}$ Pulse Width |
| **PCA9685 Driver** | PWM Channel 13 | Right-Hind Leg | Servo 2 Signal (Orange) | Hip Pitch / Femur ($\beta$) | $600 - 2400\,\mu\text{s}$ Pulse Width |
| **PCA9685 Driver** | PWM Channel 14 | Right-Hind Leg | Servo 3 Signal (Orange) | Knee Pitch / Tibia ($\gamma$) | $600 - 2400\,\mu\text{s}$ Pulse Width |

Channels 3, 7, 11, and 15 on the PCA9685 driver remain unassigned and available for future expansion (such as pan-tilt head camera servos or robotic gripper actuation).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# APPENDIX B: FIRMWARE PARAMETER CONFIGURATION SUMMARY {.unnumbered}

Table 12 consolidates the key compile-time configuration macros and programmatic constants defined across `config.h` and `config_small.h`.

**Table 12: Primary Firmware Configuration Constants**

| Configuration Constant | Header File | Programmed Value | Units / Data Type | Operational Function / Description |
| :--- | :--- | :--- | :--- | :--- |
| `LOOP_TIME` | `config.h` | `40000` | Microseconds ($\mu\text{s}$) | Main locomotion control loop period on Core 1 (25 Hz) |
| `SERVICE_LOOP_TIME` | `config.h` | `100000` | Microseconds ($\mu\text{s}$) | Slow background service task update interval on Core 0 (10 Hz) |
| `SERVICE_FAST_LOOP_TIME` | `config.h` | `40000` | Microseconds ($\mu\text{s}$) | Fast background subscription update interval on Core 0 |
| `FS_WS_THR` | `config.h` | `400` | Loop Cycles (`uint16_t`) | Communication watchdog timeout threshold before auto-stop |
| `SERIAL_BAUD` | `config.h` | `115200` | Baud (bits/sec) | Hardware UART baud rate for serial debugging and CLI |
| `PWM_CONTROLLER_TYPE` | `config.h` | `PCA9685` | Enumerated Constant | Hardware PWM driver backend selection |
| `IMU_ADDRESS` | `config.h` | `0x68` | 7-bit Hex Address | Hardware I2C slave address for MPU6050 sensor |
| `SERVO_MIN` | `config.h` | `600` | Microseconds ($\mu\text{s}$) | Minimum physical pulse width at $0.0$ radians |
| `SERVO_MAX` | `config.h` | `2400` | Microseconds ($\mu\text{s}$) | Maximum physical pulse width at $\pi$ radians ($180^\circ$) |
| `SERVO_FREQ` | `config.h` | `50` | Hertz (Hz) | Output PWM frequency of the PCA9685 controller |
| `LEG_TRIM_INC` | `config.h` | `0.002` | Radians | Incremental trim adjustment step in CLI terminal |
| `LEG_TRIM_LIMIT` | `config.h` | `0.24` | Radians ($\approx 13.75^\circ$) | Maximum allowable software trim calibration offset |
| `LEG_NUM` | `config_small.h` | `4` | Integer | Total number of articulated limbs |
| `LEG_SIZE_L1` | `config_small.h` | `0.0` | Millimeters (mm) | Co-axial hip abduction mechanical offset |
| `LEG_SIZE_L2` | `config_small.h` | `51.9` | Millimeters (mm) | Femur link center-to-center mechanical length |
| `LEG_SIZE_L3` | `config_small.h` | `50.0` | Millimeters (mm) | Tibia link center-to-center mechanical length |
| `LEG_BODY_X` | `config_small.h` | `39.5` | Millimeters (mm) | Lateral distance from body center to hip pivot |
| `LEG_BODY_Y_F` | `config_small.h` | `70.5` | Millimeters (mm) | Longitudinal distance from body center to front hip pivot |
| `LEG_BODY_Y_H` | `config_small.h` | `70.5` | Millimeters (mm) | Longitudinal distance from body center to hind hip pivot |
| `LEG_BODY_Z` | `config_small.h` | `0.0` | Millimeters (mm) | Vertical mounting offset of hip pivots |
| `LEG_POINT_X` | `config_small.h` | `56.0` | Millimeters (mm) | Default neutral standing foot lateral spread |
| `LEG_POINT_Z` | `config_small.h` | `80.0` | Millimeters (mm) | Nominal vertical standing clearance of torso |

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# APPENDIX C: WEBSOCKET BINARY COMMUNICATION PROTOCOL SPECIFICATION {.unnumbered}

To achieve real-time, low-overhead wireless teleoperation without heap memory fragmentation, communication between the client web application and the ESP32 is conducted via packed binary frames over WebSockets (`/ws`).

### 1. Motion Command Packet (Client to ESP32)
- **Transport Mode:** Binary WebSocket frame (`ArrayBuffer`).
- **Transmission Rate:** 20 Hz (every 50 ms).
- **Total Payload Size:** Exactly 14 Bytes.
- **Header Identifier:** ASCII character `'M'` (decimal 77).

**Table 13: 14-Byte Motion Command Packet Byte Map**

| Byte Offset | Field Identifier | Data Type | Encoding / Scaling Formula | Represented Physical Value |
| :--- | :--- | :--- | :--- | :--- |
| **Byte 0** | `PacketID` | `char` (1 Byte) | ASCII Character `'M'` (0x4D) | Packet Type Identifier |
| **Byte 1** | `Flags` | `uint8_t` (1 Byte) | Status / Failsafe Assert Flag | `0x00` = Neutral Stop; `0x01` = Active Vector |
| **Bytes 2–3** | `MoveX` | `int16_t` (Big-Endian) | $v_x = (\text{raw} / 10000.0) - 1.0$ | Lateral Translation: $-1.0$ to $+1.0$ |
| **Bytes 4–5** | `MoveY` | `int16_t` (Big-Endian) | $v_y = (\text{raw} / 10000.0) - 1.0$ | Longitudinal Translation: $-1.0$ to $+1.0$ |
| **Bytes 6–7** | `MoveZ` | `int16_t` (Big-Endian) | $v_z = (\text{raw} / 10000.0) - 1.0$ | Vertical Height Offset: $-1.0$ to $+1.0$ |
| **Bytes 8–9** | `RotPitch` | `int16_t` (Big-Endian) | $\omega_{pitch} = (\text{raw} / 10000.0) - 1.0$ | Body Pitch Rotation: $-1.0$ to $+1.0$ |
| **Bytes 10–11**| `RotRoll` | `int16_t` (Big-Endian) | $\omega_{roll} = (\text{raw} / 10000.0) - 1.0$ | Body Roll Rotation: $-1.0$ to $+1.0$ |
| **Bytes 12–13**| `RotYaw` | `int16_t` (Big-Endian) | $\omega_{yaw} = (\text{raw} / 10000.0) - 1.0$ | Body Yaw Rotation: $-1.0$ to $+1.0$ |

### 2. Telemetry Feedback Packet (ESP32 to Client)
- **Transport Mode:** Binary WebSocket frame (`ArrayBuffer`).
- **Transmission Rate:** 1 Hz (every 1000 ms).
- **Total Payload Size:** Exactly 10 Bytes.
- **Header Identifier:** ASCII character `'T'` (decimal 84).

**Table 14: 10-Byte Telemetry Feedback Packet Byte Map**

| Byte Offset | Field Identifier | Data Type | Encoding / Decoding Formula | Represented Telemetry Metric |
| :--- | :--- | :--- | :--- | :--- |
| **Byte 0** | `PacketID` | `char` (1 Byte) | ASCII Character `'T'` (0x54) | Telemetry Packet Identifier |
| **Byte 1** | `Flags` | `uint8_t` (1 Byte) | Bitwise Operational Flags | System health status |
| **Bytes 2–3** | `StatusBits` | `uint16_t` (Big-Endian) | 16 Individual Status Bits | Sensor active / calibration states |
| **Bytes 4–5** | `Voltage` | `int16_t` (Big-Endian) | $V = \text{raw} / 1000.0$ | Measured Battery Voltage in Volts |
| **Bytes 6–7** | `Current` | `int16_t` (Big-Endian) | $I = \text{raw} / 1000.0$ | Measured Servo Bus Current in Amperes |
| **Bytes 8–9** | `LoopTime` | `uint16_t` (Big-Endian) | $t_{loop} = \text{raw}$ | Core 1 Loop Execution Duration in $\mu\text{s}$ |

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# APPENDIX D: CALIBRATION AND TRIM TUNING PROCEDURE {.unnumbered}

Achieving symmetrical, stable quadruped locomotion requires precise mechanical and software calibration. Because hobby servomotors possess mechanical spline teeth (typically 21–25 splines per $360^\circ$, introducing a discrete physical angular error of $14.4^\circ$ to $17.1^\circ$ per spline tooth), horn installation alone cannot achieve perfect joint alignment. Software trim calibration is required to eliminate angular offsets.

### Step-by-Step Joint Alignment and Trim Tuning Procedure

1. **Physical Pre-Assembly Horn Centering:**
   - Prior to mounting mechanical leg linkages, connect the PCA9685 driver to the ESP32 and apply power.
   - Execute the calibration command via the serial CLI (`hal on` followed by `calibrate`).
   - This commands the PCA9685 to generate a continuous $1500\,\mu\text{s}$ neutral center pulse width across all 12 channels, driving all servomotors to their exact geometric center ($\frac{\pi}{2}$ or $90^\circ$).
   - Mount the 3D-printed servo horns onto the splines as close as physically possible to perpendicular ($90^\circ$) orientations:
     - Hip abduction horns oriented vertically ($Z$-axis).
     - Femur links oriented horizontally forward ($Y$-axis).
     - Tibia links oriented vertically downward (forming a $90^\circ$ right angle with the femur).
   - Secure the horns with stainless steel center-retaining screws.

2. **Benchtop Elevation and Software Trim Calibration:**
   - Elevate the assembled robot on the test stand so that all four feet hang freely without touching the ground.
   - Connect the PC to the ESP32 via USB and launch a serial terminal at 115,200 baud.
   - Issue the CLI command to inspect current EEPROM trim offsets:
     ```text
     get settings
     ```
   - For each individual joint, visually inspect alignment using an engineering square or protractor. If a joint deviates from perpendicular:
     - To adjust Left-Front femur pitch ($\beta$):
       ```text
       set trim 0 1 <offset_value>
       ```
     - Positive values increase angle; negative values decrease angle. Each trim unit corresponds to approximately $0.002$ radians ($0.115^\circ$).
   - Fine-tune all twelve joints until the four limbs form perfectly symmetrical, parallel neutral standing geometry.

3. **EEPROM Trim Persistence:**
   - Once all twelve joints are perfectly aligned, issue the CLI save command:
     ```text
     save settings
     ```
   - This writes the 12 calibrated trim bytes into flash-emulated EEPROM memory addresses 2 through 13.
   - Cycle power to the robot and verify that the firmware boots, reads EEPROM, and immediately restores the calibrated neutral standing posture.

4. **Dynamic Stance and Ground Verification:**
   - Place the robot dog onto a flat, level surface (Surface B or C).
   - Power on the 300W buck converter and verify that all four footpads make simultaneous, uniform planar contact with the ground plane without rocking or chattering.
   - Connect a smartphone to the "RobotDog" Wi-Fi access point, navigate to `http://192.168.4.1`, and test the **Sit** and **Walk** presets to confirm balanced, straight-line locomotion.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```
"""
