def get_ch1():
    return r"""
# CHAPTER 1: INTRODUCTION

## 1.1 Introduction of the Project

Mobile robotics has undergone a monumental paradigm shift over the past two decades. While traditional wheeled and tracked robotic platforms have achieved remarkable success in structured, planar environments such as paved roadways, warehouses, and factory floors, their utility degrades precipitously when confronted with unstructured, rough, discontinuous, or high-obstacle terrains. In nature, biological terrestrial organisms overwhelmingly rely on articulated legged locomotion to traverse complex landscapes, climb steep inclines, step across crevasses, and dynamically navigate non-uniform geometry. Among various biological archetypes, quadrupedal mammals—such as dogs, cats, cheetahs, and mountain goats—demonstrate an optimal balance between static stability, dynamic agility, payload capacity, energy efficiency, and kinematic versatility.

A quadruped robot is an electromechanical system possessing four articulated limbs, typically with three active degrees of freedom (DOF) per limb, culminating in a minimum of twelve independently controlled joint actuators. Unlike wheeled systems whose ground contact is continuously constrained to a single rolling surface, a quadruped relies on isolated, intermittent foot placements. This discrete contact property allows a quadruped to isolate its body core from terrain irregularities by continuously regulating the three-dimensional trajectories of its individual feet. Consequently, the study and engineering of quadrupedal robotic systems represent one of the richest interdisciplinary domains in modern robotics, demanding the seamless synthesis of theoretical kinematics, multi-body rigid dynamics, real-time operating system (RTOS) scheduling, high-current power electronics, embedded communication protocols, and interactive teleoperation systems.

Historically, advanced quadruped robots—exemplified by commercial and military systems such as Boston Dynamics' *BigDog* and *Spot*, MIT's *Cheetah*, and ANYbotics' *ANYmal*—have relied on prohibitively expensive, proprietary technologies. These industrial platforms incorporate high-bandwidth quasi-direct drive (QDD) actuators, custom high-precision planetary reducers, high-power compute clusters (such as Intel Core i7 or NVIDIA Jetson Xavier architectures), and closed-source Model Predictive Control (MPC) algorithms. The resulting unit cost—often ranging from \$30,000 to over \$100,000—creates an insurmountable barrier for undergraduate academic research, educational laboratories, hobbyist prototyping, and low-cost field inspection deployments.

In response to this barrier, recent research has explored low-cost, open-hardware quadruped robotics utilizing commercial-off-the-shelf (COTS) microcontrollers, 3D-printed thermoplastic structural chassis, and hobby-grade servomotors. This project undertakes the complete design, mechanical fabrication, electrical overhaul, mathematical derivation, firmware engineering, and software teleoperation of a small-scale, high-performance 12-DOF quadruped robot dog driven by an Espressif ESP32 dual-core microcontroller. 

The physical platform incorporates twelve high-torque TowerPro MG90S metal-gear micro servomotors mounted within a modular, lightweight fused deposition modeling (FDM) 3D-printed chassis. Each of the four legs comprises three actuated rotary joints: a hip abduction/adduction joint ($\alpha$), a hip pitch/femur joint ($\beta$), and a knee pitch/tibia joint ($\gamma$). Computing and actuation are decoupled: rather than directly driving servos using microcontroller GPIO pins, the ESP32 communicates over a high-speed 400 kHz Fast-Mode I2C bus with an external PCA9685 16-channel, 12-bit Pulse Width Modulation (PWM) servo driver. 

To overcome the severe electrical brownouts and power distribution failures that plague amateur multi-servo robots, the power subsystem is completely overhauled. An external high-power 300-Watt, 20-Ampere continuous DC-DC step-down buck converter is integrated to supply a rock-solid, dedicated 5.5-Volt power rail capable of delivering the massive dynamic current surges (>8A) demanded by twelve simultaneous servo movements. Microcontroller logic is powered via an electrically isolated supply sharing a common ground reference.

The firmware is engineered as a deterministic, multi-threaded C++ application leveraging the FreeRTOS real-time kernel native to the ESP32. Processing is segregated across the two physical Xtensa LX6 processor cores:
1. **Core 1 (Real-Time Control Loop):** Executes a strictly periodic 25 Hz (40 ms) loop dedicated to failsafe monitoring, cyclic diagonal trot gait planning, 3D Cartesian trajectory generation (providing a 30 mm vertical swing clearance), analytical closed-form 3-DOF inverse kinematics (IK) solving with spatial coordinate yaw-frame transformations, servo angle calibration, and mutex-guarded I2C transmission to the PCA9685 driver.
2. **Core 0 (Networking and System Services):** Runs an asynchronous background task dedicated to servicing an embedded HTTP web server, handling real-time bidirectional binary WebSocket communication at 20 Hz, managing emulated EEPROM non-volatile parameter persistence, updating an SSD1306 OLED hardware status display, and executing an interactive serial Command Line Interface (CLI).

Teleoperation is achieved through a fully responsive, browser-based web application served directly from the ESP32's flash memory. By utilizing a customized Node.js asset pipeline that minifies and Gzips the HTML5 and JavaScript payload into an embedded C++ header, the system requires zero external Internet access or external content delivery networks (CDNs). The client web interface provides interactive dual touch joysticks for omnidirectional translation and rotational posture control, real-time telemetry streaming (monitoring battery voltage, servo current draw, and core execution latency), and seven pre-programmed behavioral gait presets (Walk, Run, Sit, Dance, Walk Backwards, Side Step Right, and Side Step Left) which decouple complex kinematic offsets to the client browser runtime.

Through this cohesive engineering methodology, the project successfully realizes a fully untethered, highly responsive, robust, and cost-effective robotic dog platform capable of stable quadrupedal locomotion, serving as an extensible testbed for embedded robotics education and research.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.2 Problem Statement

Developing a reliable, self-contained, multi-legged robotic system on a resource-constrained embedded microcontroller involves overcoming critical electromechanical, computational, and networking challenges. Conventional DIY quadruped builds and early open-source repositories often suffer from catastrophic hardware failures, persistent firmware deadlocks, and erratic locomotion. Specifically, this project addresses and resolves five fundamental engineering problems:

### 1. Electrical Power Starvation, Current Surges, and Controller Brownouts
In an articulated 12-DOF robot, each limb relies on multiple high-torque servomotors. A standard TowerPro MG90S metal-gear micro servo exhibits a quiescent idle current of approximately 10–20 mA, an active no-load running current of 200–300 mA, and a stall/peak dynamic acceleration current exceeding 700–850 mA at 5V. During dynamic locomotion—such as a diagonal trot where two legs support the full gravitational payload while accelerating the chassis, and the remaining two legs accelerate rapidly through the air—transient current spikes across the 12 actuators regularly exceed 6 to 8 Amperes.

In the original open-source designs and DIY tutorials upon which early prototypes were based (such as the popular Instructables *ESP32 Small Robot Dog* guide), the power delivery system utilized three miniature Mini360 buck converters rated for a nominal continuous current of merely 1.8 Amperes each. When subjected to simultaneous multi-servo acceleration, these underpowered regulators suffer severe thermal throttling and instantaneous voltage collapse, dropping the supply rail below 4.2V. When the microcontroller logic shares or couples with this compromised rail, the ESP32's internal brownout detection circuitry triggers an immediate hardware reset, trapping the robot dog in an endless boot-loop and causing severe mechanical collapse.

### 2. Microcontroller GPIO Saturation and PWM Timing Jitter
Driving twelve servomotors requires twelve independent, high-precision Pulse Width Modulation (PWM) signals with pulse widths strictly regulated between $600\,\mu\text{s}$ and $2400\,\mu\text{s}$ repeating at 50 Hz. Attempting to generate these signals directly from the ESP32's internal GPIO pins using software timers (such as the legacy `ESP32_ISR_Servo` library) imposes severe CPU overhead and introduces catastrophic timing jitter. High-priority FreeRTOS hardware interrupts generated by the onboard Wi-Fi radio and Bluetooth baseband preempt software PWM timer routines, leading to distorted pulse widths, violent servo twitching, rapid gear wear, and excessive power dissipation.

### 3. I2C Bus Contention and Hardware Address Deadlocks
To relieve GPIO saturation, modern robotic designs employ external I2C-based PWM drivers such as the PCA9685. However, multi-sensor embedded systems often connect multiple peripherals to the same two-wire I2C bus (e.g., PCA9685 PWM driver, MPU6050 6-DOF Inertial Measurement Unit, SSD1306 OLED display, and INA219 current/voltage monitor). 
During early integration in this project, severe hardware deadlocks were encountered:
- An address collision occurred between the PCA9685 servo driver and a dormant INA219 power monitor, as both devices defaulted to the identical 7-bit I2C address `0x40`. This collision corrupted internal configuration registers and caused the ESP32 `Wire` library to throw fatal timeout errors (`Error 263`), completely disabling PWM generation.
- Furthermore, continuous polling of an MPU6050 IMU on a standard 100 kHz I2C bus occupied up to 15–20 ms per transaction, starving the PCA9685 driver of bus access and introducing severe stutter into the 40 ms real-time locomotion loop.

### 4. Computational Latency in Real-Time 12-DOF Inverse Kinematics
Translating desired body position, orientation (pitch, roll, yaw), and Cartesian foot trajectory coordinates into twelve precise joint angles ($\alpha, \beta, \gamma$) requires solving complex non-linear kinematic equations 25 times per second. Iterative numerical inverse kinematics algorithms (such as the Newton-Raphson method or Jacobian pseudoinverse techniques) require substantial matrix inversion operations that consume excessive processor cycles and lack guaranteed execution bounds on an embedded microcontroller. Without a closed-form, deterministic analytical kinematic solver, real-time gait synchronization becomes impossible.

### 5. High-Latency Teleoperation and Broken Asset Build Toolchains
Wireless remote control of mobile robots is frequently implemented via standard HTTP REST polling or basic JSON-over-WebSocket protocols. However, parsing textual JSON strings on an embedded microcontroller introduces substantial memory allocation overhead (heap fragmentation) and network serialization latency, resulting in sluggish command responsiveness (200–500 ms delay). 
Furthermore, legacy open-source implementations relied on outdated Node.js and Gulp build pipelines that failed during modern compilation due to broken dependencies (e.g., the infamous Node.js `primordials` error). Without an efficient, zero-dependency build system capable of bundling, minifying, and compressing web assets directly into microcontroller flash, standalone browser-based control without Internet infrastructure is unachievable.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.3 Objectives of the Project

To systematically overcome the aforementioned engineering bottlenecks and produce a production-grade, reliable quadruped robot, the primary aim of this capstone project is to design, fabricate, and implement an ESP32-controlled 12-DOF quadruped robot dog featuring closed-form inverse kinematics, a deterministic dual-core RTOS architecture, a resilient electrical power distribution network, and an embedded low-latency wireless teleoperation interface.

The specific technical objectives formulated to accomplish this aim are as follows:

1. **Hardware & Electrical Power Architecture Overhaul:**
   - Design and fabricate a robust, lightweight 3D-printed modular chassis accommodating 12 micro servomotors with balanced mass distribution and minimal joint compliance.
   - Engineer a dual-rail electrical power delivery network incorporating a dedicated 300W 20A DC-DC step-down buck converter to step down battery voltages (7.4V–11.1V) to a stable 5.5V high-current rail capable of sustaining 8A+ transient surge loads without voltage sag.
   - Establish a unified common-ground topology between the high-current servo supply and the sensitive ESP32 logic rail to eliminate ground loops and signal degradation.
   - Integrate an external PCA9685 16-channel 12-bit PWM controller to offload pulse generation from the ESP32 GPIOs, guaranteeing rock-solid signal timing at 50 Hz / 330 Hz.

2. **Kinematic Modeling and Mathematical Derivation:**
   - Formulate and implement a closed-form analytical 3-DOF inverse kinematics (IK) solver tailored for a 3-joint planar-reach leg topology, calculating hip abduction ($\alpha$), hip pitch ($\beta$), and knee pitch ($\gamma$) in constant, deterministic $O(1)$ time complexity.
   - Implement spatial coordinate transformations utilizing a planar rotation matrix $R_z(-\psi)$ to decouple body translation and yaw orientation from leg-frame displacement vectors.
   - Define joint boundary constraints and workspace reachability envelopes based on physical link lengths ($L_1 = 0\,\text{mm}, L_2 = 51.9\,\text{mm}, L_3 = 50.0\,\text{mm}$) to prevent mathematical singularities.

3. **Gait Generation and Locomotion Control:**
   - Implement a deterministic two-phase diagonal trot gait state machine alternating diagonal limb pairs (Left-Front + Right-Hind vs. Right-Front + Left-Hind) across continuous 200 ms sequence intervals.
   - Design a 3D Cartesian trajectory generator that seamlessly blends linear ground propulsion during stance phases with a parabolic vertical clearance curve providing 30 mm foot lift during swing phases.
   - Implement a predictive walk planner to extrapolate forward body displacement and compute dynamic foot targets based on incoming velocity vectors.

4. **Embedded Real-Time Dual-Core Software Architecture:**
   - Exploit the ESP32’s dual-core Xtensa LX6 processor using FreeRTOS by segregating real-time motor control onto Core 1 (executing a strictly timed 40 ms / 25 Hz loop) and asynchronous communication/networking tasks onto Core 0.
   - Implement FreeRTOS binary semaphores (`i2c_mutex`) to guarantee thread-safe, non-blocking arbitration of the shared I2C bus between Core 1 (PCA9685 updates) and Core 0 (OLED display refreshes).
   - Resolve hardware I2C address conflicts and upgrade the bus frequency to 400 kHz Fast Mode to eliminate communication latency and servo jitter.
   - Develop a failsafe communication watchdog monitor that automatically resets motion vectors to neutral within a safe timeout threshold if wireless connectivity is lost.
   - Implement non-volatile EEPROM emulation storage for persistent, byte-compact joint trim calibration offsets and Wi-Fi configuration credentials.

5. **Wireless Teleoperation and Embedded Web Engineering:**
   - Modernize the web asset compilation pipeline by replacing legacy Gulp dependencies with a custom, zero-dependency Node.js build script (`build.js`) that minifies, Gzips, and converts web assets into a C++ byte-array header (`index.html.gz.h`).
   - Host an asynchronous HTTP web server (`ESPAsyncWebServer`) directly on the ESP32, enabling zero-configuration teleoperation from any modern web browser without requiring external router infrastructure or Internet access.
   - Engineer an ultra-compact binary WebSocket protocol (`/ws`) transmitting 14-byte motion command packets and receiving 10-byte telemetry frames at 20 Hz, eliminating JSON serialization latency.
   - Develop an intuitive client user interface featuring HTML5 Canvas dual virtual joysticks, dynamic status indicators, and seven decoupled gait presets (Walk, Run, Sit, Dance, Walk Backwards, Side Step Right, Side Step Left).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.4 Learning from the Project

Executing this major capstone project from initial conception through mechanical assembly, electrical debugging, mathematical modeling, and final field testing provided profound multi-disciplinary engineering insights and practical problem-solving competencies across several core engineering domains:

### 1. Advanced Embedded Systems and Real-Time Concurrency
Working with the Espressif ESP32 dual-core Xtensa architecture under FreeRTOS provided deep experiential knowledge of real-time multi-threading, task prioritization, and inter-task communication. Implementing deterministic control loops while simultaneously hosting asynchronous network stacks reinforced the critical necessity of isolating time-critical motor control (Core 1) from unpredictable, high-latency network operations (Core 0). Gaining hands-on mastery over FreeRTOS synchronization primitives—specifically binary semaphores and mutexes—demonstrated how to prevent shared-resource corruption, avoid priority inversions, and eliminate race conditions on shared hardware buses such as I2C.

### 2. Robotics Kinematics and Multi-Body Geometry
Deriving, implementing, and debugging the analytical inverse kinematics algorithms bridged the gap between theoretical spatial mechanics and practical robotic actuation. The project provided thorough practical experience in rigid-body coordinate transformations, Euler yaw rotation matrices, planar projection techniques, and trigonometric law-of-cosines formulations. A vital learning outcome was understanding that mathematical solutions must be bounded by physical electromechanical constraints: handling trigonometric domain boundaries ($\arcsin$ and $\arccos$ inputs exceeding $[-1, 1]$), avoiding kinematic reachability singularities, and mapping abstract mathematical radians into physical servo horn splines and mechanical gear reductions.

### 3. Power Electronics, Signal Integrity, and Thermal Management
The hardware debugging phase underscored that software algorithms are fundamentally bounded by electrical power integrity. Investigating the root causes of brownout resets provided invaluable lessons in power distribution network (PDN) design, transient current surge dynamics, DC-DC buck converter topologies, and decoupling capacitor placement. Learning to measure in-rush currents, calculate thermal dissipation across switching regulators, mitigate inductive ground bounce, and implement star-grounding topologies between high-current inductive actuators and low-voltage digital logic was one of the most critical electromechanical competencies acquired.

### 4. Low-Level Hardware Communication and Protocol Debugging
Diagnosing complex hardware bugs on the I2C bus—specifically identifying the silent address clash between the PCA9685 driver and the INA219 sensor at `0x40`, and diagnosing the MPU6050 bus monopolization—developed advanced skills in embedded hardware debugging. Using hardware I2C scanners, interpreting microcontroller register dumps, analyzing I2C clock stretching, and tuning bus frequencies to 400 kHz instilled a rigorous, methodical approach to hardware troubleshooting that software simulations cannot replicate.

### 5. Full-Stack Web Development and Embedded Network Optimization
Developing the browser-based teleoperation system cultivated expertise in high-efficiency web engineering. Overcoming modern Node.js build failures by rewriting the automated build pipeline demonstrated how to integrate web asset compression (Gzip) with embedded C++ firmware. Furthermore, shifting from high-overhead JSON serialization to raw binary ArrayBuffer WebSockets revealed the paramount importance of data packing, endianness management, and zero-allocation network parsing in latency-critical Internet of Things (IoT) and robotic teleoperation applications.

### 6. Project Management, Iterative Design, and Systems Integration
Finally, the project demonstrated the realities of holistic systems engineering. Robotics is inherently interdependent: a mechanical flaw causes joint binding, which increases electrical current draw, which causes voltage sag, which triggers microcontroller brownout, which halts software execution. Mastering the ability to systematically isolate variables, formulate empirical test hypotheses, conduct iterative bench testing, and document failure modes was the overarching educational culmination of this capstone endeavor.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```
"""
