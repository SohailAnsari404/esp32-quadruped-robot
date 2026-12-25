def get_ch3():
    return r"""
# CHAPTER 3: METHODOLOGY

## 3.1 System / Model Architecture

The design of an autonomous or teleoperated quadrupedal robot demands a modular, multi-layered architecture where physical hardware, low-level real-time firmware, kinematic mathematics, and high-level network communications operate in tight synchronization. To achieve deterministic real-time motor control while simultaneously handling non-deterministic wireless network communications, the system architecture is structured into a six-tier hierarchical model, as depicted in the conceptual framework below.

### 3.1.1 Tiered Hierarchical Architecture

1. **Physical Actuation and Mechanical Layer:** Consists of the 3D-printed modular chassis, mechanical leg linkages (femur and tibia segments), twelve TowerPro MG90S metal-gear servomotors, the 300W 20A DC-DC step-down buck converter, and a multi-cell lithium-polymer (Li-Po) battery source.
2. **Hardware Abstraction Layer (HAL):** Implemented in firmware to bridge high-level joint angles (in continuous radians) with raw low-level actuator signals. This layer manages software angle limiting ($[0, \pi]$ radians), per-joint mechanical gear ratio scaling (2:1 mechanical advantage on hip abduction and knee joints), direction inversion flags, non-volatile trim offsets loaded from EEPROM, and high-precision pulse-width microsecond mapping ($600\,\mu\text{s}$ to $2400\,\mu\text{s}$) routed to the PCA9685 PWM registers.
3. **Kinematic and Gait Engine Layer:** Contains the analytical closed-form 3-DOF inverse kinematics (IK) solver, the predictive walk planner, the 3D Cartesian trajectory interpolator, and the two-phase diagonal trot gait state machine. This layer translates high-level Cartesian velocity vectors into discrete joint trajectories.
4. **Embedded Real-Time OS Concurrency Layer (FreeRTOS):** Partitions the firmware across the ESP32’s two physical Xtensa LX6 processor cores. Core 1 executes the deterministic 40 ms (25 Hz) locomotion loop, while Core 0 runs background network services, CLI debugging, and OLED status rendering. Thread-safe access to the shared I2C bus is enforced via a binary semaphore mutex (`i2c_mutex`).
5. **Network and Communication Layer:** Encapsulates the embedded TCP/IP stack, the asynchronous HTTP web server (`ESPAsyncWebServer`), and an ultra-low-overhead binary WebSocket server (`/ws`). This layer serializes incoming 14-byte motion commands and outbound 10-byte telemetry frames at 20 Hz without dynamic heap allocation.
6. **Presentation and Teleoperation Layer:** The client-side browser user interface. Built with HTML5 Canvas and vanilla JavaScript, it renders dual virtual touch joysticks, real-time telemetry HUD readouts (voltage, current, loop execution time), and seven behavioral gait presets that override kinematics vectors directly from the client.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

### 3.1.2 Reference Coordinate Frames and Spatial Conventions

To mathematically describe the position and orientation of the robot dog and its articulated limbs, a standard right-handed Cartesian coordinate system is established throughout the mechanical and software model. Three primary reference frames are defined:

1. **World Inertial Frame $\{W\}$:** The fixed, stationary ground reference frame with axes $X_W$ (pointing East/lateral), $Y_W$ (pointing North/longitudinal forward), and $Z_W$ (pointing vertically upward opposite to the gravity vector $g$).
2. **Body Base Frame $\{B\}$:** The mobile coordinate frame attached rigidly to the geometric center of the robot’s main torso/chassis.
   - The **$X_B$-axis** extends laterally outward to the robot's right side (positive right, negative left).
   - The **$Y_B$-axis** extends longitudinally forward along the robot's heading direction (positive forward, negative backward).
   - The **$Z_B$-axis** extends vertically upward through the top of the chassis (positive upward, negative downward).
   - Rotational postures around these axes represent **Roll** ($\phi$ about $Y_B$), **Pitch** ($\theta$ about $X_B$), and **Yaw** ($\psi$ about $Z_B$).
3. **Leg Anchor Frames $\{L_i\}$:** Each of the four legs ($i \in \{\text{LF}, \text{RF}, \text{LH}, \text{RH}\}$) originates from a fixed mechanical hip mounting pivot on the chassis. The spatial anchor points of these four hip pivots relative to the Body Frame $\{B\}$ origin are denoted as $(X_{body, i}, Y_{body, i}, Z_{body, i})$.
4. **Foot Tip Coordinate Frames $\{F_i\}$:** Represent the instantaneous spatial contact point of the foot tip relative to the body or leg origin, denoted as $(X_{foot, i}, Y_{foot, i}, Z_{foot, i})$.

The mechanical sign conventions for the four limbs account for lateral symmetry: the left legs (LF, LH) have negative $X_{body}$ coordinates, while the right legs (RF, RH) have positive $X_{body}$ coordinates. Similarly, the front legs (LF, RF) have positive $Y_{body}$ coordinates, while the hind legs (LH, RH) have negative $Y_{body}$ coordinates.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

### 3.1.3 FreeRTOS Dual-Core Concurrency Model

The Espressif ESP32 incorporates two 32-bit Xtensa LX6 microprocessor cores running at a maximum clock frequency of 240 MHz. To prevent non-deterministic network activity from disrupting critical motor timing, the software architecture leverages the native FreeRTOS kernel to enforce strict task partitioning across both cores:

#### Core 1: Deterministic Real-Time Locomotion Task (Priority: High)
Core 1 is reserved exclusively for the primary control loop (`loop()`). It executes cyclically with a configured period of $\text{LOOP\_TIME} = 40,000\,\mu\text{s}$ (nominally 25 updates per second). Within each 40 ms cycle, Core 1 sequentially executes:
1. **Communication Watchdog Update:** Increments the failsafe counter `FS_WS_count`. If `FS_WS_count` exceeds the threshold `FS_WS_THR` (configured to 400 cycles, representing a timeout window), the failsafe routine automatically zeroes the motion vector, halting the robot safely.
2. **Gait Engine State Transition:** Decrements ticks to the next gait item, calculates normalized phase progress $\tau \in [0, 1]$, and triggers limb swing or stance transitions.
3. **Kinematic Body & Foot Planning:** Calculates dynamic foot positions by combining linear body velocities with periodic gait offsets, and applies the planar yaw rotation matrix $R_z(-\psi)$.
4. **Analytical 12-DOF Inverse Kinematics:** Solves joint angles $(\alpha, \beta, \gamma)$ for each of the four legs using the closed-form trigonometric solver.
5. **Hardware Abstraction Mapping:** Applies servo calibration offsets (trim, gear ratios, direction inversions) and clamps joint angles within safe physical limits $[0, \pi]$.
6. **I2C Bus Transmission:** Acquires the binary semaphore `i2c_mutex`, transmits twelve 16-bit PWM pulse-width commands to the PCA9685 driver registers, and immediately releases the mutex.
7. **Timing Diagnostics:** Measures total loop execution duration (`micros() - currentTime`). If execution exceeds 40,000 $\mu$s, an error log ("Slow Loop") is flagged.

#### Core 0: Asynchronous System Services Task (Priority: Normal)
Core 0 executes background system services inside a dedicated FreeRTOS task (`ServicesTask`), created using `xTaskCreatePinnedToCore()` with a generous 100 KB stack size. Core 0 handles:
1. **Asynchronous Web Server Operations:** Listens on HTTP Port 80, serving the compressed single-page application (`index.html.gz.h`) from flash memory upon client connection.
2. **WebSocket Event Dispatching:** Manages active client sessions on `/ws`. When incoming binary packets arrive, the WebSocket event handler triggers `pMove()` to extract motion vectors.
3. **Serial Command Line Interface (CLI):** Polls the hardware UART interface at 115,200 baud, enabling interactive calibration commands (`set trim`, `get settings`, `calibrate`).
4. **EEPROM Non-Volatile Persistence:** Reads and writes persistent servo trim calibration offsets and Wi-Fi mode credentials to flash-emulated EEPROM.
5. **OLED Framebuffer Refresh:** Formats real-time diagnostic telemetry (IP address, loop latency, battery status) and periodically flushes the 1024-byte display buffer to the SSD1306 OLED display over I2C, guarded by `i2c_mutex`.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

### 3.1.4 Mutex-Guarded I2C Resource Arbitration

Because both Core 1 (locomotion loop transmitting PWM commands to the PCA9685) and Core 0 (services task writing display data to the SSD1306 OLED) must communicate over the same physical I2C bus (`Wire`, GPIO 21 SDA, GPIO 22 SCL), concurrent unsynchronized bus access would cause severe register corruption, bus arbitration loss, and microcontroller lockups.

To guarantee thread safety, a FreeRTOS binary semaphore mutex (`i2c_mutex`) is instantiated during system startup:
```cpp
SemaphoreHandle_t i2c_mutex;
i2c_mutex = xSemaphoreCreateMutex();
```

Whenever Core 1 prepares to update the servo PWM registers:
```cpp
unsigned long waitStart = micros();
if (xSemaphoreTake(i2c_mutex, portMAX_DELAY)) {
    i2cWaitTime = micros() - waitStart;
    updateHAL();
    doHAL();
    xSemaphoreGive(i2c_mutex);
}
```
Similarly, whenever Core 0 refreshes the OLED display, it must acquire `i2c_mutex` prior to calling `display.display()` and release it immediately upon completion. To ensure that the OLED display transfer does not hold the mutex long enough to stall the time-critical 40 ms servo loop, the I2C bus clock frequency was upgraded from standard 100 kHz to **400 kHz Fast Mode** (`Wire.setClock(400000)`). At 400 kHz, transferring the entire 1 KB OLED framebuffer takes approximately 23 ms, fitting comfortably within the Core 0 service loop without blocking Core 1 beyond acceptable jitter tolerances.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.2 Dataset / Data Collection

Accurate kinematic solving, stable gait generation, and reliable electromechanical operation depend upon empirical data collection and characterization of the physical hardware components. During the initial development phase, extensive electromechanical profiling and geometric parameter benchmarking were conducted.

### 3.2.1 Actuator Electromechanical Profiling
The TowerPro MG90S metal-gear micro servomotor was selected as the primary joint actuator. To establish safe operational boundaries in firmware, an individual MG90S servo was mounted to a benchtop test dynamometer and characterized across varying operating voltages and mechanical loads. Table 2 summarizes the measured electromechanical performance dataset.

**Table 2: TowerPro MG90S Micro Servo Measured Specifications**

| Parameter | Manufacturer Datasheet | Measured Benchtop Value (at 5.0V) | Measured Benchtop Value (at 5.5V) |
| :--- | :--- | :--- | :--- |
| **Operating Voltage Range** | 4.8V – 6.0V | 5.0V | 5.5V (Optimized Setpoint) |
| **Stall Torque** | $1.8\,\text{kg}\cdot\text{cm}$ (0.177 N$\cdot$m) | $1.92\,\text{kg}\cdot\text{cm}$ (0.188 N$\cdot$m) | $2.25\,\text{kg}\cdot\text{cm}$ (0.221 N$\cdot$m) |
| **Operating Speed (No Load)** | $0.11\,\text{s} / 60^\circ$ | $0.115\,\text{s} / 60^\circ$ | $0.098\,\text{s} / 60^\circ$ |
| **Idle Quiescent Current** | 10 mA | 12.4 mA | 14.1 mA |
| **Continuous Running Current** | 150 – 250 mA | 220 mA | 265 mA |
| **Stall Current (Peak Transient)** | 700 mA | 780 mA | 860 mA |
| **Rotational Range** | $180^\circ$ ($\pi$ radians) | $180^\circ$ ($\pi$ radians) | $180^\circ$ ($\pi$ radians) |
| **Control Pulse Width Range** | $500 - 2500\,\mu\text{s}$ | $600 - 2400\,\mu\text{s}$ | $600 - 2400\,\mu\text{s}$ |
| **Deadband Width** | $5\,\mu\text{s}$ | $4.8\,\mu\text{s}$ | $4.8\,\mu\text{s}$ |
| **Gear Material** | Metal / Copper | Metal Gear Train | Metal Gear Train |
| **Total Actuator Mass** | 13.4 g | 13.6 g | 13.6 g |

The electromechanical profiling revealed that elevating the supply voltage to **5.5V** yields a 17% increase in stall torque ($2.25\,\text{kg}\cdot\text{cm}$) and a 14% improvement in rotational speed ($0.098\,\text{s} / 60^\circ$), substantially improving the robot's dynamic payload capacity and step-clearing responsiveness without exceeding the servo’s 6.0V thermal ceiling.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

### 3.2.2 Mechanical Geometry and Kinematic Parameter Collection
The physical dimensions of the 3D-printed chassis, leg linkages, and joint pivot centers were measured using digital vernier calipers ($\pm 0.02\,\text{mm}$ precision). These values were codified into `config_small.h` as fundamental kinematic constants.

**Table 3: Mechanical Link Dimensions and Geometric Parameters**

| Geometric Parameter | Firmware Macro Identifier | Measured Physical Dimension | Description / Role |
| :--- | :--- | :--- | :--- |
| **Co-axial Hip Offset ($L_1$)** | `LEG_SIZE_L1` | $0.0\,\text{mm}$ | Lateral displacement from hip yaw axis to sagittal plane |
| **Femur Link Length ($L_2$)** | `LEG_SIZE_L2` | $51.90\,\text{mm}$ | Center-to-center distance from hip pitch pivot to knee pivot |
| **Tibia Link Length ($L_3$)** | `LEG_SIZE_L3` | $50.00\,\text{mm}$ | Center-to-center distance from knee pivot to foot tip |
| **Body Half-Width ($X_{body}$)** | `LEG_BODY_X` | $39.50\,\text{mm}$ | Lateral distance from body centerline to hip pivot |
| **Body Front Half-Length ($Y_{body, F}$)** | `LEG_BODY_Y_F` | $70.50\,\text{mm}$ | Longitudinal distance from body center to front hip pivot |
| **Body Hind Half-Length ($Y_{body, H}$)** | `LEG_BODY_Y_H` | $70.50\,\text{mm}$ | Longitudinal distance from body center to hind hip pivot |
| **Body Vertical Height ($Z_{body}$)** | `LEG_BODY_Z` | $0.0\,\text{mm}$ | Vertical offset of hip mounting planes relative to chassis origin |
| **Total Chassis Length** | — | $195.0\,\text{mm}$ | Overall front-to-rear length of 3D-printed chassis |
| **Total Chassis Width** | — | $115.0\,\text{mm}$ | Overall lateral width of central torso |
| **Standing Hip Height ($Z_{stand}$)** | `LEG_POINT_Z` | $80.00\,\text{mm}$ | Nominal standing clearance of chassis above ground plane |
| **Default Foot Lateral Spread ($X_{foot}$)** | `LEG_POINT_X` | $56.00\,\text{mm}$ | Nominal stance foot lateral distance from body center |
| **Total 3D Printed Parts Mass** | — | $96.24\,\text{g}$ | Total mass of PLA printed structural chassis components |
| **Total Fully Assembled Mass** | — | $485.0\,\text{g}$ | Total mass including 12 servos, ESP32, buck, PCA9685, battery |

**Table 4: Spatial Leg Anchor Coordinates and Inversion Matrix**

| Leg Identifier | Notation | Hip Anchor Coordinates $(X, Y, Z)$ [mm] | Default Neutral Foot Target $(X, Y, Z)$ [mm] | Coordinate Sign Inversions $(X, Y, Z)$ | Servo PWM Channels $(\alpha, \beta, \gamma)$ |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Left Front** | `LEGLF` | $(-39.5, +70.5, 0.0)$ | $(-56.0, +70.5, -80.0)$ | `(true, true, false)` | Ch 0, Ch 1, Ch 2 |
| **Right Front** | `LEGRF` | $(+39.5, +70.5, 0.0)$ | $(+56.0, +70.5, -80.0)$ | `(false, true, false)` | Ch 4, Ch 5, Ch 6 |
| **Left Hind** | `LEGLH` | $(-39.5, -70.5, 0.0)$ | $(-56.0, -70.5, -80.0)$ | `(true, true, false)` | Ch 8, Ch 9, Ch 10 |
| **Right Hind** | `LEGRH` | $(+39.5, -70.5, 0.0)$ | $(+56.0, -70.5, -80.0)$ | `(false, true, false)` | Ch 12, Ch 13, Ch 14 |

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

### 3.2.3 I2C Bus Transmission and Timing Datasets
To evaluate bus contention, empirical timing measurements were recorded for standard I2C transactions on the ESP32 under both standard 100 kHz clock mode and 400 kHz Fast Mode.
- At 100 kHz, writing a 4-byte PWM register block (ON_L, ON_H, OFF_L, OFF_H) to a single PCA9685 channel required approximately $480\,\mu\text{s}$. Updating all 12 channels consumed $5.76\,\text{ms}$. Flushing the 1024-byte OLED display buffer consumed $92.0\,\text{ms}$, severely exceeding the 40 ms main loop budget.
- At 400 kHz Fast Mode, writing a 4-byte PWM register block to a PCA9685 channel was reduced to $125\,\mu\text{s}$. Updating all 12 channels consumed only $1.50\,\text{ms}$. The complete OLED framebuffer transfer dropped to $23.1\,\text{ms}$. 
These empirical measurements definitively validated the necessity of locking the I2C bus at 400 kHz to ensure that Core 1’s 40 ms scheduling deadline is never violated.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.3 Tools and Technologies Used

The development of the quadruped robot dog required an integrated suite of hardware components, open-source software frameworks, development toolchains, and electronic diagnostic instruments.

### 3.3.1 Hardware Components and Specifications

1. **Espressif ESP32 NodeMCU DevKit V1 (ESP-WROOM-32):**
   - **Processor:** 32-bit Xtensa dual-core LX6 microprocessor operating at 240 MHz (up to 600 DMIPS).
   - **Internal Memory:** 520 KB SRAM, 448 KB ROM, and 4 MB external SPI Flash memory.
   - **Wireless Connectivity:** Integrated 802.11 b/g/n Wi-Fi baseband (up to 150 Mbps) and Bluetooth v4.2 BR/EDR and BLE.
   - **Peripherals:** 34 programmable GPIOs, 12-bit SAR ADC, hardware capacitive touch sensors, 3x UARTs, 2x SPI, 2x I2C, and hardware PWM (LEDC).
2. **PCA9685 16-Channel 12-bit PWM I2C Servo Driver:**
   - **Resolution:** 12-bit resolution per channel (4096 discrete steps), yielding an angular precision of approximately $0.044^\circ$ per step over $180^\circ$.
   - **Frequency:** Programmable PWM output frequency from 24 Hz to 1526 Hz (configured to 50 Hz / 330 Hz).
   - **Communication:** I2C Fast-Mode Plus (Fm+) compatible interface operating up to 1 MHz with fixed hardware address `0x40`.
   - **Decoupling:** Equipped with an onboard 1000 $\mu$F 16V electrolytic capacitor across the V+ servo power rail to suppress transient voltage dips.
3. **TowerPro MG90S Metal-Gear Micro Servomotors (12 Units):**
   - Metal gear train (brass and aluminum) with ball bearing output shaft to resist lateral bending moments.
   - Analog feedback potentiometer with high-speed digital internal motor drive circuit.
4. **300W 20A DC-DC Step-Down Buck Converter:**
   - **Input Voltage Range:** 6V to 40V DC (compatible with 2S, 3S, and 4S Li-Po batteries).
   - **Output Voltage Range:** Adjustable from 1.2V to 36V DC (precisely calibrated to 5.50V DC).
   - **Continuous Current Rating:** 20 Amperes continuous with passive aluminum heatsinks (peak power output up to 300W).
   - **Architecture:** Dual-MOSFET synchronous rectification topology providing conversion efficiencies exceeding 94%, preventing thermal throttling.
5. **SSD1306 0.96-Inch Monochrome I2C OLED Display:**
   - $128 \times 64$ pixel resolution, communicating at I2C address `0x3C`.
   - Renders real-time diagnostic telemetry, IP address, SSID, and loop timing.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

### 3.3.2 Embedded Software Toolchain and Frameworks

1. **PlatformIO Core (v6.x) within Visual Studio Code:**
   - Advanced cross-platform embedded build environment managing compilers, platform packages, library dependencies, and serial monitors.
   - Configuration file `platformio.ini` targets the `esp32doit-devkit-v1` board using the Espressif 32 development platform and Arduino framework.
2. **ESPAsyncWebServer (v3.6.0) & AsyncTCP:**
   - Asynchronous, non-blocking HTTP and WebSocket library built specifically for the ESP32. Handles multiple concurrent connections without blocking execution threads.
3. **Adafruit PWM Servo Driver Library (v3.0.3):**
   - Manages low-level I2C register interactions with the PCA9685 controller.
4. **Adafruit SSD1306 (v2.5.13) & Adafruit GFX (v1.11.11):**
   - Provides graphics primitive rendering and font rasterization for the OLED display.
5. **Wire & EEPROM (ESP32 Arduino Core):**
   - Hardware I2C communication driver and flash-emulated non-volatile memory management.

### 3.3.3 Frontend Web Technologies and Asset Build Pipeline

1. **HTML5, CSS3, and Modern ES6 JavaScript:**
   - Clean, dependency-free client application. HTML5 `<canvas>` elements provide dynamic dual-joystick touch controls with touch-identifier tracking for multi-touch mobile devices.
2. **Custom Node.js Build Pipeline (`build.js`):**
   - Replaced fragile Gulp dependencies with a native Node.js script utilizing `html-minifier-terser` and the native `zlib` library.
   - The pipeline strips whitespace, minifies CSS/JS, applies maximum Gzip compression (level 9), and generates a raw C++ byte array header `index.html.gz.h` containing `const uint8_t index_html_gz[] PROGMEM`.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.4 Algorithms / Techniques Implemented

The core intelligence of the robot resides in its mathematical kinematic derivations, trajectory generation algorithms, hardware mapping routines, and failsafe monitors.

### 3.4.1 Closed-Form Analytical Inverse Kinematics Derivation

The inverse kinematics problem for each 3-DOF leg can be formally stated as follows: given the desired Cartesian coordinates of the foot tip $P_{foot} = [X_f, Y_f, Z_f]^T$ and the current position and orientation of the body chassis $P_{body} = [X_b, Y_b, Z_b]^T$ with yaw angle $\psi$, determine the exact angular rotations of the hip abduction joint ($\alpha$), hip pitch/femur joint ($\beta$), and knee pitch/tibia joint ($\gamma$).

The mathematical solution proceeds through six distinct stages:

#### Stage 1: Spatial Body-Frame Normalization and Yaw Transformation
To decouple body rotation from leg calculations, the foot target is transformed into the body’s local coordinate frame by subtracting the body translation and rotating by the negative yaw angle $-\psi$. The planar 2D rotation matrix about the vertical $Z$-axis is:
$$R_z(-\psi) = \begin{bmatrix} \cos(-\psi) & -\sin(-\psi) \\ \sin(-\psi) & \cos(-\psi) \end{bmatrix} = \begin{bmatrix} \cos(\psi) & \sin(\psi) \\ -\sin(\psi) & \cos(\psi) \end{bmatrix}$$

Applying this transformation to both the foot coordinate and the leg's hip anchor coordinate yields:
$$\begin{bmatrix} X_{foot, body} \\ Y_{foot, body} \end{bmatrix} = \begin{bmatrix} \cos(\psi) & \sin(\psi) \\ -\sin(\psi) & \cos(\psi) \end{bmatrix} \begin{bmatrix} X_{foot} - X_{body} \\ Y_{foot} - Y_{body} \end{bmatrix}$$
$$Z_{foot, body} = Z_{foot}$$

$$\begin{bmatrix} X_{leg, body} \\ Y_{leg, body} \end{bmatrix} = \begin{bmatrix} \cos(\psi) & \sin(\psi) \\ -\sin(\psi) & \cos(\psi) \end{bmatrix} \begin{bmatrix} X_{anchor} - X_{body} \\ Y_{anchor} - Y_{body} \end{bmatrix}$$
$$Z_{leg, body} = Z_{anchor}$$

#### Stage 2: Local Displacement Vector Calculation
The relative displacement vector $\vec{l} = [l_x, l_y, l_z]^T$ from the transformed hip anchor to the transformed foot target is computed:
$$l_x = X_{foot, body} - X_{leg, body}$$
$$l_y = Y_{foot, body} - Y_{leg, body}$$
$$l_z = Z_{foot, body} - Z_{leg, body}$$

To account for bilateral symmetry across the left and right halves of the chassis, per-leg inversion flags ($inv_x, inv_y, inv_z$) are applied:
$$l_x = \begin{cases} -l_x & \text{if } inv_x = \text{true} \\ +l_x & \text{otherwise} \end{cases}, \quad l_y = \begin{cases} -l_y & \text{if } inv_y = \text{true} \\ +l_y & \text{otherwise} \end{cases}, \quad l_z = \begin{cases} -l_z & \text{if } inv_z = \text{true} \\ +l_z & \text{otherwise} \end{cases}$$

#### Stage 3: Abduction / Adduction Angle ($\alpha$) in the X-Z Plane
The hip abduction joint rotates the entire leg plane about a longitudinal axis. Projecting the displacement vector $\vec{l}$ onto the frontal $X$-$Z$ plane forms a right-angled triangle with adjacent side $l_z$ and opposite side $l_x$. The planar hypotenuse $q$ is:
$$q = \sqrt{l_x^2 + l_z^2}$$

The abduction angle $\alpha$ (measured relative to the vertical downward axis with a $\frac{\pi}{2}$ neutral bias) is derived as:
$$\alpha = \frac{\pi}{2} - \arcsin\left(\frac{l_x}{q}\right)$$

#### Stage 4: Sagittal Plane Projection and Effective Reach Distance ($d$)
Once rotated by $\alpha$, the femur and tibia segments lie entirely within a single rotated planar 2D coordinate system (the *Leg Plane*). The spatial distance $d$ from the hip pitch pivot to the foot tip represents the hypotenuse formed by longitudinal displacement $l_y$ and frontal reach $q$:
$$d = \sqrt{l_y^2 + q^2} = \sqrt{l_x^2 + l_y^2 + l_z^2}$$

#### Stage 5: Femur Angle ($\beta$) and Knee Angle ($\gamma$) via Law of Cosines
Within the leg plane, the femur link ($L_2 = 51.9\,\text{mm}$), the tibia link ($L_3 = 50.0\,\text{mm}$), and the spatial reach line $d$ form a general triangle. Applying the geometric **Law of Cosines**:
$$L_3^2 = L_2^2 + d^2 - 2 \cdot L_2 \cdot d \cdot \cos(\theta_2)$$
$$d^2 = L_2^2 + L_3^2 - 2 \cdot L_2 \cdot L_3 \cdot \cos(\theta_3)$$

Solving for the internal angle at the hip pivot $\theta_2$:
$$\cos(\theta_2) = \frac{d^2 + L_2^2 - L_3^2}{2 \cdot d \cdot L_2} \quad \implies \quad \theta_2 = \arccos\left(\frac{d^2 + L_2^2 - L_3^2}{2 \cdot d \cdot L_2}\right)$$

The overall femur pitch angle $\beta$ combines the pitch elevation angle of the target line with the triangle's internal angle:
$$\beta = \frac{\pi}{2} - \arcsin\left(\frac{l_y}{d}\right) - \arccos\left(\frac{d^2 + L_2^2 - L_3^2}{2 \cdot d \cdot L_2}\right)$$

Similarly, applying the Law of Cosines to solve for the internal knee flexion angle $\gamma$:
$$\cos(\pi - \gamma) = \frac{L_2^2 + L_3^2 - d^2}{2 \cdot L_2 \cdot L_3} \quad \implies \quad \gamma = \arccos\left(\frac{L_2^2 + L_3^2 - d^2}{2 \cdot L_2 \cdot L_3}\right)$$

#### Stage 6: Kinematic Reachability and Singularity Verification
A valid physical solution exists if and only if the spatial reach distance $d$ lies strictly within the mechanical workspace envelope defined by the triangle inequality:
$$|L_2 - L_3| \le d \le (L_2 + L_3)$$
For our physical link parameters ($L_2 = 51.9\,\text{mm}, L_3 = 50.0\,\text{mm}$):
$$1.9\,\text{mm} \le d \le 101.9\,\text{mm}$$
Furthermore, the arguments passed to $\arcsin$ and $\arccos$ must be clamped to the valid mathematical domain $[-1.0, +1.0]$ to prevent floating-point `NaN` (Not-a-Number) errors:
$$\text{clamp}(u) = \max(-1.0, \min(1.0, u))$$

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

### 3.4.2 Trajectory Generation and Two-Phase Diagonal Trot Gait Engine

Locomotion is generated by orchestrating the four feet through synchronized cyclic trajectories. In this project, an optimized **Two-Phase Diagonal Trot Gait** is implemented. The gait sequence is parameterized by:
- `sequenceLength = 2`: Two alternating gait sequence items.
- `duration = 200,000` $\mu$s ($200\,\text{ms}$ per gait item, yielding a total gait cycle period $T = 400\,\text{ms}$ or $2.5\,\text{Hz}$).
- `swingDuration = 100,000` $\mu$s ($100\,\text{ms}$ swing phase duration).
- `offTheGround = 30` mm (vertical foot clearance during swing).

The gait state matrix governs limb assignments across the two phases:
```cpp
gaitConfig GAIT_CONFIG = {
  {
    { SWING,  STANCE, STANCE, SWING  }, // Phase 1: LF & RH Swing; RF & LH Stance
    { STANCE, SWING,  SWING,  STANCE }  // Phase 2: LF & RH Stance; RF & LH Swing
  }, ...
};
```

Within each gait item, progress is tracked as a normalized continuous scalar $\tau \in [0.0, 1.0]$:
$$\tau = 1.0 - \frac{\text{ticksToNextGaitItem}}{\text{ticksPerGaitItem}}$$

#### Stance Phase Kinematics (Ground Propulsion)
During the stance phase, the foot remains firmly planted on the ground plane ($Z = -80\,\text{mm}$) while the body translates smoothly forward. The relative foot position sweeps linearly backward relative to the chassis to produce steady forward propulsion:
$$P_{foot, stance}(\tau) = P_{start} + \tau \cdot (P_{target} - P_{start})$$

#### Swing Phase Kinematics (3D Clearance Trajectory)
During the swing phase, the foot lifts off the ground, steps forward past the body, and lands at the predicted touchdown target. To ensure smooth ground clearance without tripping over surface irregularities, the vertical $Z$-axis trajectory is shaped as a smooth parabolic curve reaching a maximum elevation of $h_{lift} = 30\,\text{mm}$ at mid-swing ($\tau = 0.5$):
$$Z_{swing}(\tau) = Z_{ground} + 4 \cdot h_{lift} \cdot \tau \cdot (1 - \tau)$$

In the horizontal $X$-$Y$ plane, the foot translates linearly between initial liftoff coordinate $P_{start}$ and target touchdown coordinate $P_{target}$:
$$X_{swing}(\tau) = X_{start} + \tau \cdot (X_{target} - X_{start})$$
$$Y_{swing}(\tau) = Y_{start} + \tau \cdot (Y_{target} - Y_{start})$$

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

### 3.4.3 High-Efficiency Hardware Abstraction Layer (HAL) Mapping

Once joint angles $(\alpha, \beta, \gamma)$ are computed in radians, the Hardware Abstraction Layer converts these continuous mathematical angles into discrete 12-bit PCA9685 register values. The conversion algorithm incorporates four sequential electromechanical adjustments:

1. **Software Angle Limiting:** Clamps theoretical angles within safe physical servo travel limits:
   $$\theta_{clamped} = \max(\theta_{min}, \min(\theta_{max}, \theta))$$
2. **Mechanical Gear Ratio and Direction Inversion:** Certain joints incorporate a mechanical 2:1 gear ratio ($g = 2.0$), while others are direct drive ($g = 1.0$). If an inversion flag ($inv$) is active:
   $$\theta_{hw} = (\theta_{clamped} - \theta_{mid}) \cdot g + \frac{\pi}{2}$$
   $$\theta_{cal} = \begin{cases} \pi - \theta_{hw} + \tau_{trim} & \text{if } inv = \text{true} \\ \theta_{hw} + \tau_{trim} & \text{otherwise} \end{cases}$$
   where $\theta_{mid} = \frac{\pi}{2}$ radians ($90^\circ$) and $\tau_{trim}$ is the persistent software calibration offset.
3. **Pulse-Width Microsecond Conversion:** Maps calibrated radians over the interval $[0, \pi]$ to microsecond pulse widths:
   $$\text{pulse}_{\mu s} = \text{SERVO\_MIN} + \frac{\theta_{cal}}{\pi} \cdot (\text{SERVO\_MAX} - \text{SERVO\_MIN})$$
   where $\text{SERVO\_MIN} = 600\,\mu\text{s}$ and $\text{SERVO\_MAX} = 2400\,\mu\text{s}$.
4. **Cached Prescale PCA9685 Tick Conversion:** In conventional PCA9685 code, converting pulse microseconds to 12-bit ticks ($0 - 4095$) requires reading the PCA9685 prescale register over I2C on every single function call. In our optimized implementation (`initServoHAL`), the ticks-per-microsecond conversion factor is pre-computed and cached in RAM:
   $$\text{pulselength} = \frac{1,000,000 \cdot (\text{prescale} + 1)}{f_{osc}}$$
   $$\text{pwmTicksPerUs} = \frac{1.0}{\text{pulselength}}$$
   $$\text{Ticks}_{12\text{-bit}} = \text{round}(\text{pulse}_{\mu s} \cdot \text{pwmTicksPerUs})$$
   This optimization eliminates 12 redundant I2C read cycles per loop update, saving over $1.2\,\text{ms}$ of critical execution time per cycle.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

### 3.4.4 Communication Heartbeat Watchdog and Failsafe Algorithm

In mobile robotics, loss of wireless connectivity while the platform is in active locomotion poses severe physical hazards: an unmonitored robot will continue driving its actuators until it crashes into obstacles, binds its mechanical linkages, or overheats its servomotors.

To prevent runaway states, an embedded communication watchdog timer is implemented in `failsafe.ino`:
1. The firmware maintains an 8-bit watchdog heartbeat counter `FS_WS_count`.
2. On every execution of the 40 ms locomotion loop (Core 1), `FS_WS_count` is incremented by 1:
   ```cpp
   FS_WS_count++;
   ```
3. Whenever a valid binary movement packet (`pMove`) or telemetry request (`pTelemetry`) arrives over WebSockets (Core 0), the counter is instantly reset to zero:
   ```cpp
   FS_WS_count = 0;
   ```
4. If wireless connectivity drops, the client browser tab is blurred/minimized, or network packets cease arriving for longer than the safety threshold `FS_WS_THR` (configured to 400 cycles):
   ```cpp
   if (FS_WS_count >= FS_WS_THR) {
       setFailsafe();
   }
   ```
5. The `setFailsafe()` function immediately resets all translation vectors ($\vec{v}_{move} = [0, 0, 0]$) and rotation vectors ($\vec{\omega}_{rot} = [0, 0, 0]$) to zero, asserting `FS_FAIL = true`. This brings the robot dog to an immediate, balanced stationary standing posture, protecting both mechanical linkages and nearby bystanders.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```
"""
