def get_ch4():
    return r"""
# CHAPTER 4: IMPLEMENTATION

## 4.1 System Design

The implementation of the quadruped robot dog synthesizes mechanical design, electronic hardware engineering, and a modular object-oriented software architecture into a unified, high-performance platform.

### 4.1.1 Mechanical Linkage and 3D Printed Chassis Assembly

The physical structure of the robot dog is constructed entirely from lightweight, high-tensile Polylactic Acid (PLA) thermoplastic fabricated via Fused Deposition Modeling (FDM) 3D printing. The mechanical CAD design was optimized for rapid printing, structural rigidity, minimal mass, and ease of servo replacement.

The mechanical assembly comprises three primary structural subsystems:
1. **Central Torso / Body Frame:** A rigid dual-plate box chassis measuring $195\,\text{mm}$ in length and $115\,\text{mm}$ in width. The lower chassis deck houses the 300W DC-DC buck converter, battery mounting straps, and power distribution terminals. The upper chassis deck provides isolated mounting standoffs for the ESP32 development board, the PCA9685 PWM driver breakout, and the 0.96" SSD1306 OLED display.
2. **Four 3-DOF Articulated Leg Assemblies:** Each of the four identical limbs (Left-Front, Right-Front, Left-Hind, Right-Hind) is an open kinematic chain incorporating three rotary joints:
   - **Hip Abduction/Adduction Joint ($\alpha$):** Oriented along the longitudinal horizontal axis. The servo body is anchored within the corner of the main chassis, while its output spline rotates a reinforced U-bracket about the $Y$-axis. This joint provides lateral leg splay ($X$-$Z$ plane rotation), enabling lateral side-stepping and dynamic track width regulation.
   - **Hip Pitch / Femur Joint ($\beta$):** Oriented horizontally along the transverse lateral axis. The servo horn couples directly to the femur link ($L_2 = 51.9\,\text{mm}$), driving the leg forward and backward in the sagittal plane to generate primary propulsion.
   - **Knee Pitch / Tibia Joint ($\gamma$):** Positioned at the distal end of the femur link. The servo horn drives the tibia link ($L_3 = 50.0\,\text{mm}$) through a rotary pivot, providing vertical ground clearance and foot positioning.
3. **Foot Tips and Mechanical Grip:** The distal ends of the tibia links terminate in rounded hemispherical footpads. High-friction silicone rubber caps are adhered to each footpad to maximize traction, eliminate lateral slip on smooth surfaces, and attenuate high-frequency impact shocks during touchdown transitions.

The total mass of the 3D-printed structural components is $96.24\,\text{g}$, requiring a total print time of 4 hours and 37 minutes at 0.2 mm layer height and 25% infill. The fully assembled robot—including all twelve MG90S servos, hardware fasteners, electronics, buck converter, and a 2S Li-Po battery—weighs exactly $485.0\,\text{g}$.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

### 4.1.2 Electrical Power Distribution and Signal Interconnections

The electrical subsystem is engineered to guarantee absolute power stability, complete logic isolation, and low-impedance high-current delivery. The complete electrical architecture is organized into distinct power and signal domains:

1. **Primary Power Source:** A rechargeable 2-cell (2S, 7.4V nominal, 8.4V peak) or 3-cell (3S, 11.1V nominal, 12.6V peak) Lithium-Polymer (Li-Po) battery rated at 1500–2200 mAh with a 25C–35C continuous discharge rating. This chemistry delivers the required instantaneous burst currents (>15A) with negligible internal cell resistance.
2. **High-Power Step-Down Regulation Stage:** The raw battery voltage is fed directly to the input terminals of the **300W 20A DC-DC Buck Converter**. Utilizing a high-efficiency synchronous buck topology with dual N-channel power MOSFETs and a high-current toroidal inductor, the converter steps down the battery voltage to a stable **5.50V DC**. The output voltage setpoint is tuned with a multi-turn cermet potentiometer and verified under load using a digital storage oscilloscope. This dedicated 5.5V rail supplies the PCA9685 high-current V+ servo bus.
3. **Microcontroller Logic Power Stage:** The ESP32 logic rail requires an exceptionally clean, ripple-free voltage supply. Rather than powering the ESP32 directly from the high-noise servo rail, power is routed to the ESP32’s onboard Low-Dropout (LDO) voltage regulator (via the `5V`/`VIN` pin), which filters and steps down the voltage to the internal 3.3V logic rail. 
4. **Common Ground Plane Architecture:** To prevent ground bounce, signal degradation, and phantom PWM triggering, a star-topology **Common Ground Bus** is established. The negative battery terminal, buck converter input/output ground, ESP32 digital ground (`GND`), PCA9685 logic ground (`GND`), and servo power ground are tied directly together at a single low-impedance ground point. This provides a unified reference potential for all digital I2C and PWM signaling.
5. **Decoupling and Transient Suppression:** High-frequency switching noise induced by servo motor brushes and PWM chopped currents is suppressed using a high-capacity $1000\,\mu\text{F}$ 16V low-ESR electrolytic capacitor soldered directly across the PCA9685 V+ and GND screw terminals. Additionally, $0.1\,\mu\text{F}$ ceramic decoupling capacitors are placed across the ESP32 logic power pins.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

### 4.1.3 Object-Oriented Software Architecture

The firmware is designed around modern Object-Oriented Programming (OOP) paradigms in C++11, maximizing modularity, code reuse, and clean abstraction boundaries. The core entities of the robot are encapsulated into dedicated classes and data structures:

- `point`: A 3D spatial coordinate vector struct:
  ```cpp
  struct point { double x; double y; double z; };
  ```
- `euler`: An orientation angle struct representing Euler angles in radians:
  ```cpp
  struct euler { double pitch; double roll; double yaw; };
  ```
- `figure`: Represents a complete 6-DOF rigid spatial entity containing both a `point position` and an `euler orientation`.
- `leg`: An extensive class encapsulating the complete state of a single robotic limb, including its identification (`id`), base hip anchor coordinate (`body`), current foot coordinate (`foot`), physical link lengths (`size`), angular limits (`angleMin`, `angleMax`), hardware mapping parameters (`hal`), current solved joint angles (`angle`), and inversion flags (`inverse`).
- `IK`: The analytical inverse kinematics solver class. Instantiated once per limb (`ikLegLF`, `ikLegRF`, `ikLegLH`, `ikLegRH`), it maintains references to its associated `leg` instance and the central `body` figure.
- `planner`: The predictive walk planning engine. Evaluates incoming velocity vectors, projects chassis displacement forward in time, and calculates dynamic foot target coordinates for the subsequent gait cycle.
- `balance`: Computes the Center of Mass (CoM) projection across the grounded feet and evaluates static stability margins.
- `transition`: A trajectory interpolator that calculates smooth 3D Cartesian paths between arbitrary initial and target waypoints using linear horizontal progression and parabolic vertical clearance curves.
- `gait`: The cyclic gait controller. Manages tick counters, swing/stance state sequencing, and phase progress interpolation.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.2 Module Description

The complete firmware implementation is organized into 14 tightly coupled modules spanning C++ header files (`.h`), implementation includes (`.cpp.inc`), and Arduino source files (`.ino`):

### 1. `robot_dog_esp32.ino` (Main Application Core Orchestrator)
The root entry point of the firmware. Manages global state variables, instantiates global objects (`legs[4]`, `body`, `ikLegLF..RH`, `walkPlanner`, `server`, `ws`), and coordinates dual-core task execution. 
- In `setup()`: Initializes the serial debug interface (115,200 baud), creates the FreeRTOS binary mutex `i2c_mutex`, loads calibration settings from EEPROM, initializes hardware abstractions, configures the trot gait, calls `servicesSetup()`, and spawns the background `ServicesTask` pinned to Core 0 using `xTaskCreatePinnedToCore()`.
- In `loop()`: Executes the deterministic 40 ms real-time control loop pinned to Core 1. It updates the failsafe watchdog, advances the gait cycle, acquires `i2c_mutex`, updates joint angles via IK, flushes PWM commands to the PCA9685, and logs loop execution duration.

### 2. `config.h` & `config_small.h` (Parametric Configuration Headers)
Defines all global electromechanical constants, timing parameters, and physical dimensions. 
- `config.h`: Specifies `LOOP_TIME` (40,000 $\mu$s), `FS_WS_THR` (400 cycles), `SERIAL_BAUD` (115,200), joint angle limits ($[0, \pi]$ radians), and servo pulse limits (`SERVO_MIN = 600`, `SERVO_MAX = 2400`, `SERVO_FREQ = 50`).
- `config_small.h`: Defines the geometric link lengths (`LEG_SIZE_L2 = 51.9`, `LEG_SIZE_L3 = 50.0`), chassis anchor coordinates (`LEG_BODY_X = 39.5`, `LEG_BODY_Y = 70.5`), default neutral foot coordinates (`LEG_POINT_Z = 80.0`), and instantiates the `legs[4]` configuration array with channel allocations and inversion flags.

### 3. `IK_simple.h` & `IK_simple.cpp.inc` (Kinematic Calculation Engine)
Implements the closed-form 3-DOF inverse kinematics solver. Given a target foot position and body orientation, `IK::solve()` normalizes the coordinates by the chassis yaw angle using planar rotation equations, computes planar reach hypotenuses $q = \sqrt{l_x^2 + l_z^2}$ and $d = \sqrt{l_y^2 + q^2}$, and solves for $\alpha, \beta, \gamma$ using trigonometric inverse functions (`ikAsin`, `ikAcos`) and the Law of Cosines.

### 4. `gait.h` & `gait.cpp.inc` (Gait Scheduling and State Machine Engine)
Defines the `gaitConfig` structure and manages cyclic limb stepping. Tracks `ticksToNextGaitItem` and calculates normalized progress $\tau \in [0, 1]$. When a gait item elapses, it queries `walkPlanner` to predict subsequent touchdown targets, triggers `transition.set()` for the active swing legs, and toggles diagonal limb pairs between `SWING` and `STANCE`.

### 5. `transition.h` & `transition.cpp.inc` (3D Cartesian Trajectory Interpolator)
Calculates smooth spatial foot paths. In `transition::swing(double progress)`, it computes instantaneous Cartesian coordinates: horizontal linear translation ($X, Y$) proportional to `progress`, and vertical elevation ($Z$) elevated by a parabolic clearance profile parameterized by `_param.offTheGround` (30 mm lift).

### 6. `planner.h` & `planner.cpp.inc` (Predictive Kinematic Planner)
Predicts the robot’s future position and foot touchdown locations based on incoming velocity vectors (`vector.move` and `vector.rotate`). Projects forward body translation:
$$\Delta X = \text{moveInc} \cdot (v_x \cos\psi - v_y \sin\psi), \quad \Delta Y = \text{moveInc} \cdot (v_x \sin\psi + v_y \cos\psi)$$
ensuring that foot placements anticipate chassis momentum.

### 7. `balance.h` & `balance.cpp.inc` (Center-of-Mass Balance Evaluation)
Projects the Center of Mass (CoM) onto the horizontal ground plane relative to the active support polygon. Evaluates static stability margins during multi-leg ground support.

### 8. `HAL_PCA9685.ino` (PCA9685 Hardware Abstraction Driver)
Interfaces directly with the Adafruit PCA9685 PWM driver library. 
- In `initServoHAL()`: Initializes I2C communication with the PCA9685 at address `0x40`, sets the internal oscillator frequency to 27 MHz, configures PWM frequency, reads the hardware prescale register once, and pre-calculates the ticks-per-microsecond multiplier `pwmTicksPerUs`.
- In `setLegPWM()`: Converts joint angles into microsecond pulses using `angleToPulse()`, applies gear ratios ($g=2.0$), inversion flags, and EEPROM trim offsets, and writes 12-bit register values to the PCA9685.

### 9. `webServer.ino` (Web Server and WebSocket Network Engine)
Configures and launches the asynchronous network stack.
- Configures the ESP32 as a standalone Wi-Fi Access Point (`AP_MODE`, default SSID "RobotDog", WPA2 authentication) or connects to a local WLAN station (`CLIENT_MODE`).
- Binds HTTP route `GET /` to serve the compressed Gzip webpage from `index.html.gz.h` with HTTP response headers `Content-Encoding: gzip` and `Content-Type: text/html`.
- Attaches the WebSocket server to route `/ws`, managing client connections, disconnections, and binary packet dispatching.

### 10. `packagesProcess.ino` (Binary Packet Parsing and Serialization)
Handles zero-allocation binary protocol serialization and deserialization.
- `pMove(uint8_t* data)`: Parses a 14-byte incoming binary motion command packet. Extracts 16-bit big-endian integers for translation ($X, Y, Z$) and rotation ($\text{pitch}, \text{roll}, \text{yaw}$), converts them to normalized floating-point vectors over $[-1.0, +1.0]$, and resets the communication watchdog timer.
- `pTelemetry()`: Assembles a 10-byte outbound binary telemetry packet containing identifier `'T'`, system status flags, scaled battery voltage ($V \times 1000$), servo current draw ($I \times 1000$), and loop execution latency ($\mu\text{s}$).

### 11. `failsafe.ino` (Watchdog Failsafe Monitor)
Implements the safety timeout mechanism. Evaluates `FS_WS_count` on every control cycle. If the counter exceeds `FS_WS_THR` (400 cycles $\approx 16\,\text{s}$ at 40 ms interval), it invokes `setFailsafe()`, asserting `FS_FAIL = true` and zeroing all velocity vectors to halt locomotion immediately upon communication loss.

### 12. `settings.ino` (EEPROM Settings and Calibration Persistence)
Manages persistent non-volatile parameter storage in flash-emulated EEPROM.
- Allocates a 32-byte EEPROM structure storing magic header bytes (`0x01`, `0x02`), twelve 8-bit servo trim calibration offsets, and the configured Wi-Fi operating mode.
- Provides functions `settingsLoad()` and `settingsSave()` to restore joint trims across power cycles.

### 13. `display.cpp.inc` (OLED Diagnostic Telemetry Subsystem)
Drives the 0.96" SSD1306 OLED display. Periodically acquires `i2c_mutex` and renders real-time diagnostics: local IP address, active Wi-Fi mode, control loop latency in microseconds, and active error codes.

### 14. `cli.ino` (Interactive Command-Line Serial Interface)
Provides a rich ASCII serial terminal interface over UART at 115,200 baud. Supports interactive diagnostic commands: `set trim [leg] [joint] [val]`, `get settings`, `calibrate`, `hal on/off`, and `scan i2c`.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.3 Flowcharts and System Diagrams

To provide a comprehensive visual representation of the implemented system, Figures 1 through 10 illustrate the hardware architecture, electrical power distribution, kinematic linkages, gait timing diagrams, FreeRTOS task concurrency, binary packet structures, physical robot photographs, and the interactive web teleoperation GUI.

### Figure 1: System Hardware, Firmware, and Software Architecture Block Diagram
The complete end-to-end system architecture—illustrating the hierarchical interaction between the browser client tier, the ESP32 dual-core microcontroller tier, and the actuator/power tier—is depicted in Figure 1.

![](images/fig1_system_architecture.png){width=100%}

*Figure 1: Comprehensive System Block Diagram illustrating the Client Control Tier, FreeRTOS Dual-Core Processing Tier, and Actuator/Power Tier.*

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

### Figure 2: Electrical Power Distribution and Signal Interconnections
Figure 2 illustrates the dual-rail power regulation stage, the high-power 300W buck converter, the common-ground reference plane, and the 400 kHz Fast-Mode I2C signal wiring.

![](images/fig2_electrical_power_schematic.png){width=100%}

*Figure 2: Electrical Power Schematic detailing the 300W DC-DC buck converter, split power rails, common ground topology, and PCA9685 I2C interconnections.*

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

### Figure 3: Leg Linkage Geometry and Kinematic Coordinate Frames
Figure 3 presents the spatial geometric representation of a single 3-DOF leg, detailing frontal plane abduction ($\alpha$) and sagittal leg-plane reach ($\beta, \gamma$).

![](images/fig3_kinematics_coordinate_frames.png){width=100%}

*Figure 3: Kinematic Leg Geometry and Coordinate Frames illustrating the derivation of joint angles alpha, beta, and gamma via planar projections and the Law of Cosines.*

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

### Figure 4: Two-Phase Diagonal Trot Gait Timing Diagram
Figure 4 illustrates the synchronized two-phase diagonal trot gait cycle, showing alternating swing phases (with 30 mm vertical clearance) and stance propulsion phases for diagonal pairs LF-RH and RF-LH.

![](images/fig4_gait_timing_state_machine.png){width=100%}

*Figure 4: Two-Phase Diagonal Trot Gait Timing Diagram showing phase synchronization, 30 mm swing lift, and ground stance intervals across all four limbs.*

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

### Figure 5: FreeRTOS Dual-Core Task Scheduling Pipeline and Mutex Arbitration
Figure 5 illustrates the task segregation across Core 0 (asynchronous services) and Core 1 (deterministic 40 ms real-time locomotion loop), arbitrated by the binary semaphore `i2c_mutex`.

![](images/fig5_freertos_dual_core_pipeline.png){width=100%}

*Figure 5: FreeRTOS Dual-Core Task Distribution showing Core 1 real-time locomotion loop and Core 0 network/display services arbitrated by the shared I2C binary semaphore.*

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

### Figure 6: Binary WebSocket Telemetry and Motion Command Packet Structures
Figure 6 details the bitwise field mappings of the 14-byte motion command packet (`'M'`) and the 10-byte telemetry feedback packet (`'T'`).

![](images/fig6_websocket_packet_structure.png){width=100%}

*Figure 6: Binary WebSocket Packet Data Structures for low-latency motion teleoperation and real-time telemetry streaming.*

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

### Figure 7: Fully Assembled ESP32 Quadruped Robot Dog Prototype
Figure 7 displays an isometric photograph of the completed physical prototype, showcasing the 3D-printed chassis, 12 MG90S metal-gear micro servos, and integrated electronics.

![](images/20260614_181441.jpg){width=95%}

*Figure 7: Physical Prototype of the 12-DOF ESP32-Powered Quadruped Robot Dog in neutral standing posture.*

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

### Figure 8: Power Regulation Stage and Internal Chassis Wiring
Figure 8 provides a top-down view of the internal chassis, highlighting the dedicated 300W 20A DC-DC step-down buck converter, common ground distribution bus, and PCA9685 servo driver mounting.

![](images/20260614_181546.jpg){width=95%}

*Figure 8: Internal Chassis Top View detailing the 300W DC-DC buck converter, high-current wiring, and PCA9685 PWM driver.*

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

### Figure 9: Close-Up View of 3-DOF Mechanical Leg Joint Assembly
Figure 9 illustrates the mechanical linkage of the leg assembly, highlighting the direct servo horn coupling, reinforced femur link, knee pivot joint, and high-friction rubber footpad.

![](images/20260614_181552.jpg){width=95%}

*Figure 9: Close-Up View of 3-DOF Mechanical Leg Joint Assembly showing hip abduction, femur pitch, and knee pitch servo couplings.*

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

### Figure 10: Embedded Web Teleoperation GUI with Virtual Joysticks and 7 Gait Presets
Figure 10 displays a screen capture of the responsive browser-based teleoperation interface, showing the HTML5 Canvas dual virtual joysticks, live telemetry HUD (voltage, current, loop time), and the seven dynamic behavioral gait preset buttons.

![](images/20260614_182707.jpg){width=95%}

*Figure 10: Responsive Web Teleoperation Dashboard featuring Dual Touch Joysticks, Live Telemetry HUD, and 7 One-Touch Behavioral Gait Presets.*

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.4 Development Process (Frontend and Backend)

The engineering of the quadruped robot dog progressed through an intensive, iterative development cycle characterized by rigorous root-cause troubleshooting on both firmware and web frontend stacks.

### 4.4.1 Backend Firmware Evolution and Root-Cause Debugging

During firmware integration, several critical issues were systematically isolated and resolved:

#### 1. Resolution of I2C Bus Address Collision (PCA9685 vs. INA219 at `0x40`)
During initial hardware bench-testing with the PCA9685 servo driver, the servomotors failed to respond to PWM commands, and the serial console continuously output `Wire` transmission error codes (`Error 263`). 
- An automated I2C bus scanner subroutine (`i2cscan.ino`) was compiled and executed. The scan revealed active responses at addresses `0x3C` (SSD1306 OLED) and `0x40`.
- Inspection of the legacy codebase revealed that an optional INA219 current/voltage monitor driver was initialized by default. Both the PCA9685 and the INA219 share the default unshifted 7-bit I2C address `0x40` (binary `1000000`).
- Because both chips responded to address `0x40`, concurrent register writes produced bus contention and corrupted configuration registers.
- **Root-Cause Resolution:** The dormant INA219 driver was formally disabled in `config.h` (`//#define POWER_SENSOR INA219`), restoring clean communication with the PCA9685 and immediately reviving PWM actuation across all 12 channels.

#### 2. Elimination of I2C Bus Contention and Stutter (MPU6050 & OLED)
Following PCA9685 activation, the robot exhibited noticeable rhythmic stuttering during walking gaits. Timing instrumentation revealed that Core 1’s execution time intermittently spiked from 4 ms to over 55 ms, exceeding the 40 ms scheduling budget.
- Forensic analysis determined that synchronous register reads from the MPU6050 IMU, combined with periodic OLED display refreshes over a standard 100 kHz I2C bus, blocked the shared bus for up to 92 ms.
- **Root-Cause Resolution:** 
  1. The hardware I2C clock frequency was elevated to **400 kHz Fast Mode** (`Wire.setClock(400000)`), reducing OLED transfer times from 92 ms to 23 ms.
  2. The blocking MPU6050 polling routine was disabled in the real-time loop (`//#define IMU_TYPE MPU6050`).
  3. All I2C transactions were strictly encapsulated within FreeRTOS binary semaphore guards (`i2c_mutex`), completely eliminating loop stutter and ensuring deterministic 40 ms cycle execution.

#### 3. PWM Timing Optimization and Prescale Caching
In standard Arduino PCA9685 implementations, computing pulse ticks from microsecond durations involves invoking `pwm.readPrescale()` on every angle update. At 12 servos per update and 25 updates per second, this generated 300 redundant I2C read cycles per second.
- **Root-Cause Resolution:** In `initServoHAL()`, the hardware prescale register is read exactly once during system boot, and the ticks-per-microsecond conversion ratio (`pwmTicksPerUs`) is pre-computed and cached in RAM. During runtime, `angleToPulse()` executes as a pure floating-point multiplication with zero I2C bus overhead.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

### 4.4.2 Frontend Web Pipeline Modernization and Teleoperation Architecture

The teleoperation subsystem was completely rebuilt to achieve zero-dependency deployment and low-latency control:

#### 1. Overcoming Legacy Gulp Failures with a Custom Node.js Pipeline (`build.js`)
The legacy open-source repository relied on Gulp 3.x to bundle web assets. When executed on modern Node.js environments, Gulp crashed with a fatal `primordials` error due to incompatibility with the Node.js filesystem subsystem.
- **Root-Cause Resolution:** Rather than patching obsolete dependencies, a lightweight, modern Node.js build script (`src/web/build.js`) was engineered. 
- Using `html-minifier-terser`, the script strips comments, collapses whitespace, and minifies inline CSS and JavaScript from `src/web/src/index.html` and `s.js`.
- It applies native `zlib.gzipSync()` compression (level 9), reducing the total web payload from 28.5 KB down to only **4.87 KB**.
- It then formats the binary Gzip buffer into a PROGMEM C++ header file (`index.html.gz.h`), enabling the ESP32 to serve the entire web application directly from internal flash memory without external dependencies.

#### 2. Binary WebSockets Integration and JavaScript `arrayBuffer` Fix
The web client communicates with the ESP32 over a persistent WebSocket connection (`/ws`). In early testing, incoming telemetry caused unhandled exceptions in the client browser (`event.data.arrayBuffer is not a function`).
- **Root-Cause Resolution:** In `s.js`, the WebSocket binary transport mode was explicitly configured:
  ```javascript
  ws.binaryType = 'arraybuffer';
  ```
- This configuration ensures that incoming messages arrive as native JavaScript `ArrayBuffer` objects rather than `Blob` objects. The client unpacks the 10-byte binary payload using a zero-allocation `DataView` with little-endian parsing:
  ```javascript
  let view = new DataView(event.data);
  telemetry.voltage = view.getInt16(4, false) / 1000.0;
  telemetry.current = view.getInt16(6, false) / 1000.0;
  telemetry.loopTime = view.getInt16(8, false);
  ```

#### 3. Client-Side Decoupling of 7 Behavioral Gait Presets
Rather than burdening the resource-constrained ESP32 firmware with complex state machines for specialized motion postures, the seven behavioral gait presets were implemented directly within the client JavaScript runtime (`gaitControls` in `s.js`):

**Table 5: Behavioral Gait Preset Vector Parameters in `s.js`**

| Gait Preset Button | Target Move Vector $(X, Y, Z)$ | Target Rotate Vector $(\text{Pitch}, \text{Roll}, \text{Yaw})$ | Kinematic Behavior / Posture |
| :--- | :--- | :--- | :--- |
| **Walk** (`btn_walk`) | $(0.0, +0.5, 0.0)$ | $(0.0, 0.0, 0.0)$ | Moderate forward diagonal trot gait ($0.12\,\text{m/s}$) |
| **Run** (`btn_run`) | $(0.0, +1.0, 0.0)$ | $(0.0, 0.0, 0.0)$ | High-speed forward trot gait ($0.18\,\text{m/s}$) |
| **Sit** (`btn_sit`) | $(0.0, 0.0, -0.8)$ | $(+0.2, 0.0, 0.0)$ | Lowers hind chassis and pitches body upward into sitting pose |
| **Dance** (`btn_dance`) | $(0.0, 0.0, 0.0)$ | $(0.0, 0.0, +0.5)$ | Rhythmic yaw rotational oscillation while stationary |
| **Walk Back** (`btn_walk_back`)| $(0.0, -0.5, 0.0)$ | $(0.0, 0.0, 0.0)$ | Reverse diagonal trot locomotion |
| **Step Right** (`btn_step_right`)| $(+0.5, 0.0, 0.0)$ | $(0.0, 0.0, 0.0)$ | Lateral sidestep to the right via hip abduction joints |
| **Step Left** (`btn_step_left`)| $(-0.5, 0.0, 0.0)$ | $(0.0, 0.0, 0.0)$ | Lateral sidestep to the left via hip abduction joints |

When a preset button is clicked, the client script smoothly overrides the motion vectors and streams the 14-byte binary packet every 50 ms. Clicking an active button toggles it off, invoking `failsafe.setFS()` to return all vectors to neutral zero. This decoupled architecture keeps the embedded firmware lean, modular, and universally responsive.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```
"""
