def get_ch2():
    return r"""
# CHAPTER 2: LITERATURE REVIEW / RELATED WORK

## 2.1 Related Studies and Existing Systems

The development of legged mobile robots has captivated roboticists, biomechanists, and computer scientists for over four decades. Unlike wheeled platforms, whose movement is fundamentally constrained by continuous surface contact and smooth planar geometries, legged biological systems possess an extraordinary ability to navigate irregular, disjointed, and three-dimensionally complex environments. This chapter provides a rigorous review of foundational literature, traces the historical evolution of quadrupedal robotic systems, critiques previous open-source and embedded architectures, evaluates kinematic modeling and gait planning methodologies, and synthesizes a comprehensive comparative analysis against state-of-the-art platforms.

### 2.1.1 Evolution of Legged Locomotion and Quadruped Robotics

The modern era of dynamic legged robotics originated in the early 1980s with Marc Raibert’s pioneering work at the Carnegie Mellon University and Massachusetts Institute of Technology (MIT) Leg Laboratories. Raibert established that legged locomotion is inherently dynamic rather than statically stable. His seminal work on single-legged planar and 3D hopping machines demonstrated that steady locomotion could be decoupled into three independent, orthogonal control loops:
1. **Hopping Height Control:** Regulating vertical thrust during the stance phase to maintain vertical oscillatory energy.
2. **Forward Speed Control:** Regulating the angle of attack of the leg during the flight/swing phase to position the foot relative to the neutral point, counteracting tipping moments.
3. **Body Posture Control:** Applying joint torques between the body and leg during stance to maintain a level chassis attitude (zero pitch and roll).

Raibert’s foundational three-part controller formed the theoretical bedrock upon which multi-legged systems were subsequently built. In the 1990s and 2000s, Boston Dynamics scaled these principles into hydraulic quadrupeds of unprecedented power and mobility. *BigDog* (2005), funded by DARPA, demonstrated dynamic trot and pace gaits across mud, ice, and rocky inclines, utilizing high-pressure hydraulic actuators driven by an onboard two-stroke internal combustion engine. While acoustically deafening and mechanically complex, *BigDog* proved that active feedback control using high-bandwidth force and inertial sensing could achieve human-level disturbance rejection.

Over the subsequent decade, Boston Dynamics transitioned from hydraulic actuation to high-voltage electromechanical systems, culminating in *Spot* (2016). *Spot* represents the current commercial gold standard in quadrupedal robotics, incorporating proprietary high-torque frameless brushless DC (BLDC) motors paired with custom high-reduction planetary gearboxes, multi-camera visual Simultaneous Localization and Mapping (SLAM), and advanced Model Predictive Control (MPC) running on multi-core x86 and ARM processors. Concurrently, MIT’s Biomimetic Robotics Laboratory, under Sangbae Kim, pioneered the *MIT Cheetah* series (Cheetah 1, 2, 3, and Mini Cheetah). The *Mini Cheetah* revolutionized academic research by demonstrating that low-gear-ratio (typically 6:1 to 9:1) quasi-direct drive (QDD) actuators with high-bandwidth proprioceptive motor current sensing could achieve explosive backflips, high-speed gallops, and robust blind rough-terrain locomotion without delicate joint force sensors.

ANYbotics expanded industrial inspection capabilities with *ANYmal*, a quadruped equipped with custom Series Elastic Actuators (SEAs). SEAs incorporate mechanical springs in series with the motor output, providing physical shock absorption, energy storage, and intrinsic passive mechanical compliance during high-velocity impacts. More recently, commercial manufacturers such as Unitree Robotics (*Unitree A1, Go1, Go2, and B2*) have democratized access to medium-scale quadruped research platforms by leveraging mass-manufactured QDD actuators and integrated depth perception at price points ranging from \$2,500 to \$15,000.

Despite these extraordinary commercial and academic advancements, industrial and professional research quadrupeds remain economically inaccessible for individual students, general undergraduate engineering curricula, and budget-constrained educational institutions. Consequently, there exists a profound demand for low-cost, open-hardware quadruped platforms capable of emulating core kinematic and gait control principles using widely accessible embedded components.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

### 2.1.2 Open-Source and Educational Robotic Platforms

To bridge the accessibility divide, the global robotics and open-source hardware communities have produced several notable small-scale educational quadrupeds:

1. **Stanford Doggo (2019):** Developed by the Stanford Student Robotics club, *Doggo* is an open-source, highly agile quadruped utilizing co-axial brushless DC drone motors paired with 2-stage timing belt transmissions (6:1 ratio) to drive 2-DOF SCARA-style leg linkages. Doggo achieved remarkable vertical jumps of over 1.0 meter and executed backflips. However, Doggo’s design is physically large, mechanically intricate, requires specialized carbon fiber waterjet-cut plates, costs approximately \$3,000 in raw components, and requires complex dual-motor coordination per limb, placing it outside the scope of low-cost micro-robotics.
2. **Stanford Pupper (2020):** Following Doggo, Stanford University introduced *Stanford Pupper*, a 12-DOF quadruped specifically designed for robotics education. Pupper utilizes twelve JX-PDI-HV5932MG high-voltage hobby servomotors, a Raspberry Pi 4 companion computer running Ubuntu/ROS, and a Teensy 4.0 microcontroller for low-level PWM generation. While highly capable and supported by structured university curricula, Pupper’s bill of materials totals \$900–\$1,200, its high-power digital servos draw up to 25 Amperes, and its mechanical assembly requires precision-machined aluminum standoffs and high-density carbon structural components.
3. **Petoi Bittle (OpenCat) (2020):** Created by Rongzhong Li, *Bittle* is a palm-sized, injection-molded 9-DOF or 10-DOF quadruped based on custom micro-servos and an ATmega328P / ESP32 controller board (NyBoard). Bittle is exceptionally lightweight (<300g) and affordable (\$250–\$300). However, Bittle employs an atypical 2-joint spring-assisted leg configuration per limb rather than an authentic 3-DOF mammalian limb geometry (abduction/adduction is omitted), limiting its ability to execute true lateral stepping, yaw turning, and generalized Cartesian inverse kinematics.
4. **Mini Pupper (2021):** Developed by MangDang, *Mini Pupper* is an open-source 12-DOF desktop quadruped powered by a Raspberry Pi and custom digital bus servos. It supports ROS2 and OpenCV SLAM navigation. However, it relies on proprietary serial bus servos that communicate via a daisy-chained serial protocol rather than standard PWM, increasing replacement costs and complicating direct microcontroller integration.

The limitations of these existing educational platforms highlight a distinct void: the need for an ultra-low-cost (< \$100), fully 12-DOF quadruped utilizing standard commercial-off-the-shelf micro servomotors, 3D-printable thermoplastics, and a ubiquitous dual-core embedded IoT microcontroller (ESP32) running an end-to-end open-source software stack.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

### 2.1.3 Architectural Critique of Prior ESP32 Quadruped Implementations

The specific codebase and mechanical lineage upon which this project originated traces back to the pioneering open-source work of Gleb Devyatkin (*SovGVD/esp32-robot-dog-code*, 2020–2021) and the viral Instructables project *ESP32 Small Robot Dog*. While conceptually brilliant in demonstrating that an ESP32 could execute inverse kinematics and host a web-based control page, a comprehensive architectural analysis revealed critical electromechanical, computational, and software flaws that rendered previous implementations fragile, erratic, and prone to catastrophic failure.

A detailed forensic examination identified five fatal design bottlenecks in the prior state of the art:

#### 1. The Dangerous Direct-Drive GPIO Paradigm
In early DIY implementations, the developer configured the ESP32’s internal general-purpose input/output (GPIO) pins to directly synthesize twelve individual 50 Hz PWM servo control waveforms using software interrupt libraries (specifically `ESP32_ISR_Servo`). This approach possesses severe architectural hazards:
- **Timer Preemption and Jitter:** The ESP32 is a System-on-Chip (SoC) whose internal FreeRTOS kernel dynamically prioritizes high-bandwidth Wi-Fi radio baseband processing and Bluetooth stack interrupts. When the wireless radio receives or transmits packets, hardware interrupts routinely preempt the software PWM timer ISRs. This introduces severe timing jitter (pulse width variances of $\pm 50\,\mu\text{s}$ to $100\,\mu\text{s}$), causing the servos to violently twitch, overheat, and jitter uncontrollably during active network communication.
- **Microcontroller Current Starvation:** Furthermore, standard digital GPIO pins are specified for a maximum sink/source current of 12–20 mA. While the PWM signal line theoretically sinks minimal current into a servo's internal control board, high-frequency switching noise and inductive kickback from poorly decoupled servo signal lines routinely inject transient voltage spikes directly into the ESP32 silicon, damaging internal GPIO multiplexers.

#### 2. Underpowered Power Regulation and Chronic Brownout Loops
The original hardware build powered twelve TowerPro MG90S metal-gear servomotors using three parallel Mini360 step-down buck converter modules. 
- The Mini360 is an ultra-compact monolithic buck regulator based on the MPS MP2307 IC, featuring an integrated internal high-side MOSFET rated for a nominal continuous load of only 1.8 Amperes (with a thermal limit of 3.0A peak for brief fractions of a second).
- An individual MG90S micro servo draws approximately 250 mA during steady motion, but draws up to 750–850 mA under heavy gravitational load or stall conditions.
- When four legs (comprising twelve active servos) execute a dynamic trot gait, instantaneous transient currents surge between 6.0 and 8.5 Amperes.
- Dividing this surge across three Mini360 modules forces each converter to deliver nearly 2.8A, exceeding their safe continuous thermal boundary. Under this extreme load, the converters suffer severe thermal foldback and instantaneous voltage collapse (sagging from 5.0V down to <3.8V).
- Because the ESP32 board in the original design was powered from the same collapsing power bus, the ESP32’s internal Brownout Detector (BOD) triggered an immediate system reset. As the servos lost power, the load vanished, allowing voltage to recover, causing the ESP32 to reboot, re-energize the servos, collapse the voltage again, and enter an infinite, violent reboot cycle.

#### 3. Dormant I2C Bus Address Collisions
In an attempt to upgrade to external PCA9685 PWM drivers, earlier firmware iterations integrated an INA219 high-side I2C current and voltage sensor alongside an SSD1306 OLED display. However, both the PCA9685 PWM driver and the INA219 breakout module share the exact same default 7-bit hardware I2C slave address: `0x40` (binary `1000000`). 
- When the ESP32 initiated I2C transmissions to register `0x40`, both devices simultaneously acknowledged the address byte and drove the open-drain SDA line low.
- Subsequent register configuration writes intended for the PCA9685 corrupted the INA219 configuration registers, and vice versa.
- This address contention caused complete I2C bus lockups, throwing fatal `Wire` transmission timeout errors (`Error 263`), leaving the PCA9685 in an uninitialized sleep state, and rendering the servos completely unresponsive.

#### 4. I2C Bus Monopolization by Inertial Sensors
Attempts to integrate an MPU6050 6-DOF IMU to achieve dynamic posture stabilization introduced severe timing degradation. In the legacy firmware, multi-byte burst reads of accelerometer and gyroscope registers were executed synchronously within the main motor control loop over a standard 100 kHz I2C bus. 
- A single full register read of the MPU6050, combined with floating-point trigonometric sensor fusion calculations (Madgwick/Mahony filtering), occupied 12–16 ms of execution time.
- Adding the transmission time required to transfer twelve 16-bit PWM register pairs to the PCA9685 and update the 1024-byte OLED framebuffer resulted in total loop durations exceeding 55–65 ms.
- Because the target locomotion update period was configured for 40 ms (25 Hz), the main control loop consistently fell behind its scheduling deadline ("Slow Loop" warnings), resulting in jerky, stuttering limb trajectories and loss of dynamic gait synchronization.

#### 5. Broken Web Pipeline and JavaScript WebSocket Serialization
The browser-based teleoperation interface in the legacy repository depended on an obsolete Node.js build configuration utilizing Gulp 3.x. Following modern Node.js engine updates (Node v12+ and v14+), the Gulp build script crashed immediately due to the breaking change in internal `graceful-fs` bindings (the widespread `ReferenceError: primordials is not defined` error). As a consequence, developers were unable to modify or rebuild the web interface.
Furthermore, the client JavaScript application (`s.js`) contained an asynchronous type handling error: when handling incoming binary WebSocket packets containing real-time telemetry, the script invoked `event.data.arrayBuffer()`—a method valid only for Blob objects—while the WebSocket instance lacked an explicit binary type configuration. This triggered unhandled JavaScript runtime exceptions, breaking real-time telemetry rendering on the client dashboard.

Recognizing and systematically resolving these five foundational failure modes constitutes the core technical motivation and achievement of this capstone project.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

### 2.1.4 Kinematics in Legged Locomotion: Analytical vs. Numerical Methods

Kinematics forms the mathematical bridge between Cartesian task-space coordinates (the desired 3D spatial position of the robot's feet relative to its body) and actuator joint-space variables (the angular rotations of the servomotors). For an open-chain articulated kinematic mechanism, two complementary formulations exist:

1. **Forward Kinematics (FK):** Computes the Cartesian spatial position and orientation of the end-effector (foot tip) given the known joint angles ($\theta_1, \theta_2, \dots, \theta_n$). For any serial kinematic chain, forward kinematics is deterministic, non-iterative, and possesses a unique closed-form solution derived via successive homogeneous transformation matrices using the Denavit-Hartenberg (D-H) convention:
   $$T_0^n = T_0^1(\theta_1) T_1^2(\theta_2) \dots T_{n-1}^n(\theta_n) = \begin{bmatrix} R & P \\ 0 & 1 \end{bmatrix}$$
2. **Inverse Kinematics (IK):** Inversely computes the required joint angles given a desired spatial end-effector coordinate $P = [x, y, z]^T$. Unlike forward kinematics, inverse kinematics is fundamentally non-linear, mathematically transcendental, and may yield multiple valid geometric configurations (e.g., knee-elbow vs. knee-backward configurations), singular degenerate states, or no physically reachable solution if the target lies outside the mechanical workspace.

In robotic literature, inverse kinematics is solved via two broad methodologies:

#### Numerical / Iterative Methods
Numerical solvers compute joint angles by minimizing a kinematic error function using differential kinematics governed by the system Jacobian matrix $J(q)$:
$$\dot{x} = J(q) \dot{q} \quad \implies \quad \Delta q \approx J^\dagger(q) \Delta x$$
where $J^\dagger$ represents the Moore-Penrose pseudoinverse, $J^\dagger = J^T (J J^T)^{-1}$, or a Damped Least Squares (Levenberg-Marquardt) formulation to handle kinematic singularities:
$$J^* = J^T (J J^T + \lambda^2 I)^{-1}$$

*Critical Evaluation:* While numerical IK algorithms are universally applicable to redundant serial manipulators of arbitrary kinematic topology, they possess severe disadvantages for resource-constrained embedded microcontrollers. Numerical methods require iterative matrix inversions, consume unpredictable CPU cycles per convergence cycle (violating hard real-time deterministic deadlines), suffer from numerical drift, and can become trapped in local mathematical minima.

#### Analytical / Closed-Form Geometric Methods
Analytical inverse kinematics involves deriving exact, closed-form algebraic and trigonometric equations that directly express joint angles as explicit functions of target Cartesian coordinates:
$$q_i = f_i(x, y, z)$$
For a 3-DOF articulated leg where the primary hip abduction joint rotates about a longitudinal axis and the subsequent femur and tibia links rotate in a perpendicular sagittal plane, the kinematic chain can be decomposed into two decoupled planar sub-problems. By applying planar trigonometric projections and the geometric Law of Cosines, the joint angles $(\alpha, \beta, \gamma)$ can be solved in a single computational pass without iteration.

*Critical Evaluation:* Analytical closed-form IK guarantees strict $O(1)$ deterministic execution time, requires negligible memory allocation, executes within microseconds on a 240 MHz microcontroller, and eliminates iterative divergence. Consequently, an optimized analytical closed-form solver was chosen and implemented as the mathematical engine of this project.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

### 2.1.5 Biomimetic Gait Taxonomies and Stability Margins

Legged locomotion in terrestrial quadrupeds is organized into distinct, repeating periodic movement sequences termed *gaits*. Biologists and roboticists classify gaits according to their *duty factor* ($D$) and relative phase relationships:
- **Duty Factor ($D$):** The fraction of the total stride period ($T$) during which a given foot remains in contact with the ground (the *stance phase*):
  $$D = \frac{t_{stance}}{T}$$
- When $D \ge 0.5$, the gait is classified as a *walking/crawling gait*, ensuring that at least two (and frequently three or four) feet are simultaneously in ground contact.
- When $D < 0.5$, the gait is classified as a *running/aerial gait*, wherein dynamic flight phases occur where no feet touch the ground.

The primary quadrupedal gaits documented in robotics literature include:
1. **The Crawl / Wave Gait:** Characterized by high duty factors ($D \approx 0.75$). Only one leg swings at any given instant while the remaining three legs maintain ground contact. The sequence progresses cyclically: Left-Hind $\to$ Left-Front $\to$ Right-Hind $\to$ Right-Front. The crawl gait is *statically stable*: the vertical projection of the robot’s Center of Mass (CoM) remains strictly enclosed within the triangular *Support Polygon* formed by the three grounded feet at all times. While exceptionally stable, the crawl gait is inherently slow.
2. **The Trot Gait:** A symmetric, medium-speed biomimetic gait where diagonal limb pairs move in synchronized phase ($D \approx 0.5$). Diagonal Pair 1 (Left-Front and Right-Hind) executes a swing phase while Diagonal Pair 2 (Right-Front and Left-Hind) executes a stance phase, followed by an alternating phase reversal. The support polygon during a trot collapses into a dynamic line connecting the two grounded diagonal feet. Consequently, the trot is *dynamically stable*: stability is governed by continuous forward momentum and rapid foot placement rather than static balance.
3. **The Pace Gait:** Lateral limb pairs move in unison (Left-Front and Left-Hind vs. Right-Front and Right-Hind). While common in camels and certain dog breeds, pacing induces severe lateral rolling moments, demanding active roll stabilization.
4. **The Bound and Gallop:** High-speed asymmetric gaits where front legs and hind legs strike the ground in rapid pairs or non-periodic sequences, requiring high-power elastic energy storage unsuited for hobby servomotors.

*Design Selection:* For this project, the **Two-Phase Diagonal Trot Gait** was selected and engineered. The trot provides the ideal synthesis of mechanical simplicity, balanced gravitational load distribution across the 300W power rail, smooth forward propulsion, and high visual biomimetic fidelity.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

### 2.1.6 Wireless Teleoperation Protocols in Mobile Robotics

Real-time teleoperation of an untethered mobile robot demands a wireless communication channel characterized by minimal transmission latency, low framing overhead, robust bi-directional streaming, and compatibility with standard client devices (smartphones, tablets, laptops) without requiring specialized client-side native software.

In robotics literature, four primary application-layer networking protocols are utilized:
1. **HTTP REST (Representational State Transfer):** Relies on standard stateless HTTP GET and POST requests over TCP. While universally supported by all web browsers, HTTP incurs catastrophic overhead: every single command requires initiating a TCP handshake, transmitting large ASCII headers (200–500 bytes per request), and tearing down or maintaining keep-alive connections. At command frequencies of 20 Hz, HTTP polling overwhelms microcontroller network buffers, introduces latencies exceeding 250 ms, and causes severe packet starvation.
2. **MQTT (Message Queuing Telemetry Transport):** A lightweight publish-subscribe messaging protocol operating over TCP. While optimized for low-bandwidth IoT sensor reporting, MQTT requires an external centralized broker (e.g., Mosquitto). Introducing a third-party broker into a direct point-to-point robotic teleoperation link introduces unnecessary network hops, configuration complexity, and single-point-of-failure vulnerability.
3. **Raw UDP (User Datagram Protocol) Sockets:** Provides connectionless, ultra-low-overhead datagram transmission with zero acknowledgement latency. While ideal for high-bandwidth drone control, standard web browsers running sandboxed JavaScript cannot directly open raw UDP sockets due to browser security restrictions.
4. **WebSockets (RFC 6455):** Establishes a persistent, full-duplex, bi-directional communication channel over a single TCP connection initiated via an HTTP handshake. Once connected, WebSocket framing overhead is remarkably small (only 2 to 6 bytes per frame). Crucially, WebSockets are natively supported by all modern HTML5 browser runtimes and support raw binary payload transmission (`ArrayBuffer`).

*Design Selection:* By deploying an asynchronous WebSocket server (`AsyncWebSocket`) directly within the ESP32’s flash memory and transmitting packed binary structs (14 bytes for motion commands, 10 bytes for telemetry feedback) at 20 Hz, the teleoperation subsystem achieves instantaneous control response (<15 ms round-trip latency) with zero heap allocation on the microcontroller.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

### 2.1.7 Comprehensive Comparative Matrix of Quadruped Platforms

To formally establish the contributions and contextual positioning of this capstone project within the broader landscape of modern quadrupedal robotics, Table 1 synthesizes a multi-dimensional comparative analysis benchmarking the present ESP32 quadruped against leading commercial, academic, and open-source platforms.

**Table 1: Comprehensive Comparative Analysis of Quadruped Robotics Platforms**

| Platform Name | Actuation Technology | Degrees of Freedom | Primary Microcontroller / Compute | Power Supply & Delivery Architecture | Teleoperation & Communication Interface | Kinematics & Control Paradigm | Approximate Total Cost (USD) | Open Source Hardware / Software |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Boston Dynamics Spot** | Custom High-Torque BLDC + Proprietary Reducers | 12 DOF | Multi-Core x86 Intel Core i7 + ARM Cortex + Real-time FPGAs | 48V 605Wh Li-Ion Battery + High-Density Custom DC-DC | Dedicated Tablet via Encrypted Dual-Band Wi-Fi / LTE | Non-linear MPC + Whole-Body Control + Visual SLAM | \$75,000+ | Closed Source (Proprietary Commercial) |
| **MIT Mini Cheetah** | Custom Quasi-Direct Drive (QDD) BLDC (6:1 Planetary) | 12 DOF | Dual STM32F446 Microcontrollers + PC-104 Intel Core i7 | 24V Li-Po Battery + Custom Power Distribution Board | Wi-Fi / Custom RF Remote via Custom LCM Packets | Convex MPC + Whole-Body Virtual Model Control | \$10,000 – \$15,000 | Open Source Academic (Code/CAD Available) |
| **Unitree Go1 Air** | High-Torque QDD BLDC Motors + Integrated Drivers | 12 DOF | ARM Cortex Microcontrollers + Quad-Core Raspberry Pi 4 | 22.2V 6000mAh Li-Po Battery + Integrated BMS | 2.4GHz Handheld Controller + iOS/Android App (Wi-Fi) | Proprietary Closed-Loop MPC + Foot Force Sensing | \$2,700 – \$3,500 | Partially Open (User SDK Available) |
| **Stanford Pupper** | High-Voltage Digital Servos (JX-PDI-HV5932MG) | 12 DOF | Teensy 4.0 (600 MHz) + Raspberry Pi 4 Companion | 2S 7.4V Li-Po Battery + External Buck Regulators | Bluetooth Wireless Gamepad (PS4 DualShock) | Closed-Form Analytical IK + Bezier Gait Planning | \$900 – \$1,200 | Fully Open Source (Stanford Robotics Club) |
| **Petoi Bittle (OpenCat)** | Custom Micro Servos (P1S Digital Coreless) | 9–10 DOF | ATmega328P (16 MHz) or ESP32 (NyBoard V1) | 7.4V Li-Ion Battery + Onboard Dual LDO Regulators | Bluetooth BLE / Infrared Remote / Serial CLI | Kinematic Look-Up Tables + Pre-recorded Poses | \$250 – \$320 | Open Source Commercial (Petoi LLC) |
| **Original Instructables ESP32 Dog** | Analog/Digital Micro Servos (MG90S) | 12 DOF | ESP32 DevKit V1 (Direct GPIO Drive via Software PWM) | 7.4V Li-Po Battery + 3x Mini360 Buck Converters (1.8A each) | Embedded Web Server (HTTP / Legacy JSON WebSockets) | Simplified Planar IK (No reachability or mutex protection) | \$60 – \$80 | Open Source (SovGVD / Instructables) |
| **Present Capstone Project** | 12x TowerPro MG90S Metal-Gear Micro Servos | 12 DOF | Espressif ESP32 Dual-Core (240 MHz) + PCA9685 I2C Driver | 2S/3S Li-Po Battery + Dedicated 300W 20A Buck Converter | Direct Embedded Binary WebSockets (20 Hz) + Dual Virtual Joysticks | Closed-Form Analytical 3-DOF IK + 2-Phase Trot Gait + FreeRTOS Mutex | **\$65 – \$85** | **Fully Open Source, Modular, and Documented** |

As clearly demonstrated by Table 1, the system engineered in this project achieves a full 12-DOF articulated quadruped configuration with closed-form inverse kinematics, dual-core RTOS thread isolation, high-current electrical safety, and responsive binary web teleoperation at a total material cost below \$100, establishing an exceptional educational benchmark for advanced embedded robotics.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```
"""
