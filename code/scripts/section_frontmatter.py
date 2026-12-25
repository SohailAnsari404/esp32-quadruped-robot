def get_frontmatter():
    return """
# A Capstone Project Report {.unnumbered}

## On {.unnumbered}

# DESIGN AND IMPLEMENTATION OF AN ESP32-BASED QUADRUPED ROBOT DOG WITH INVERSE KINEMATICS, FREERTOS DUAL-CORE SCHEDULING, AND REAL-TIME WIRELESS TELEOPERATION {.unnumbered}

**Submitted during 7th/8th semester in partial fulfilment of the requirements for the award of degree of**

### Bachelor of Technology {.unnumbered}
#### in {.unnumbered}
### Computer Science & Engineering {.unnumbered}

**by**

**Name of Student: [Student Name]**  
**University Roll No.: [Roll Number]**  
**Registration No.: [Registration Number]**

**Under the supervision of**

**Guide Name: [Mentor/Guide Name]**  
**Designation: [Assistant Professor / Associate Professor]**  

<br>

![](images/ymca_logo.png){width=140px}

<br>

**Department of Computer Science & Engineering**  
**FACULTY OF INFORMATICS & COMPUTING**  
**J.C. Bose University of Science & Technology, YMCA**  
**Faridabad – 121006, Haryana, India**  
**July-Dec 2026**

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# CANDIDATE’S DECLARATION {.unnumbered}

I hereby certify that the work which is being presented in this Project titled **“DESIGN AND IMPLEMENTATION OF AN ESP32-BASED QUADRUPED ROBOT DOG WITH INVERSE KINEMATICS, FREERTOS DUAL-CORE SCHEDULING, AND REAL-TIME WIRELESS TELEOPERATION”** in partial fulfilment of the requirements for the award of the degree of **Bachelor of Technology in Computer Science & Engineering** and submitted to **“J.C. Bose University of Science and Technology, YMCA, Faridabad”**, is an authentic record of my own work carried out under the supervision of **[Guide Name / Mentor Name]**, Department of Computer Science & Engineering.

The work contained in this project has not been submitted to any other University or Institute for the award of any degree or diploma by me.

<br><br><br><br>

------------------------------------------  
**(Student’s Signature)**  
**Name of Student:** [Student Name]  
**Roll No:** [Roll Number]  
**Date:** [Submission Date]  
**Place:** Faridabad, Haryana  

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# CERTIFICATE {.unnumbered}

It is hereby certified that the project titled **“DESIGN AND IMPLEMENTATION OF AN ESP32-BASED QUADRUPED ROBOT DOG WITH INVERSE KINEMATICS, FREERTOS DUAL-CORE SCHEDULING, AND REAL-TIME WIRELESS TELEOPERATION”** submitted by **[Student Name] (Roll No: [Roll Number])** of **4th Year (7th/8th Semester)** to **“J. C. Bose University of Science and Technology, YMCA, Faridabad”** for the award of the degree of **Bachelor of Technology in Computer Science & Engineering** is a record of a bonafide work carried out by him/her in the Project Lab – J.C. Bose University of Science and Technology, YMCA, Faridabad under my supervision as mentor for **DEC-2026** examination.

In my opinion, the project has reached the standards of fulfilling the requirements of the regulations relating to the degree.

<br><br><br><br>

------------------------------------------  
**[Guide / Mentor Name]**  
(Mentor)  
**Designation:** [Designation of Mentor]  
Department of Computer Science & Engineering  
J.C. Bose University of Science & Technology, YMCA, Faridabad  

<br><br>

------------------------------------------  
**Head of Department (CSE)**  
Department of Computer Science & Engineering  
Faculty of Informatics & Computing  
J.C. Bose University of Science & Technology, YMCA, Faridabad  

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# ACKNOWLEDGEMENT {.unnumbered}

I have taken efforts in this project. However, it would not have been possible without the kind support and help of many individuals. I would like to extend my sincere thanks to all of them.

I am highly indebted to my mentor **[Guide Name]** for their invaluable guidance, constant supervision, technical insights, and for providing necessary facilities regarding the project, as well as for their continuous encouragement and support throughout the design, implementation, and debugging stages of this capstone project.

I would like to express my sincere gratitude towards the **Head of Department, Department of Computer Science & Engineering**, and the respected faculty members of **J.C. Bose University of Science and Technology, YMCA, Faridabad** for their kind cooperation, administrative assistance, and laboratory resources which greatly facilitated the completion of this research and development work.

I also express my deep gratitude to my parents, family, and peers for their constant moral encouragement, patience, and assistance during long debugging and bench-testing sessions. I would like to express special thanks to the open-source robotics research community, whose shared kinematic foundations, driver libraries, and technical discussions provided a strong springboard for this project.

<br><br><br>

------------------------------------------  
**(Student’s Signature)**  
**Name:** [Student Name]  
**Roll No:** [Roll Number]  
**Department of Computer Science & Engineering**  
**J.C. Bose University of Science & Technology, YMCA, Faridabad**  

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# ABSTRACT {.unnumbered}

This capstone project presents the complete mechanical, electronic, algorithmic, and software design of an agile, low-cost, 12-degree-of-freedom (12-DOF) quadruped robotic dog powered by an Espressif ESP32 dual-core microcontroller. Biomimetic quadruped platforms possess remarkable mobility over non-uniform terrains compared to traditional wheeled robots, yet their real-time embedded implementation poses severe engineering challenges: non-linear inverse kinematics (IK), dynamic current surges causing microcontroller brownouts, high-frequency pulse-width modulation (PWM) timer saturation, and high-latency teleoperation bottlenecks.

To resolve these challenges, this project introduces a thoroughly revamped hardware architecture coupled with an optimized real-time operating system (FreeRTOS) software framework. On the physical actuation layer, the 12 joint degrees of freedom are driven by high-torque MG90S metal-gear micro servos mounted on a lightweight 3D-printed modular chassis. To prevent catastrophic voltage drops and brownout resets caused by servo stall currents exceeding 8 Amperes, power distribution is decoupled: an external 300W 20A DC-DC step-down buck converter supplies a stable, dedicated 5.5V servo power rail, while an isolated common-ground logic rail powers the microcontroller. High-resolution PWM generation is completely offloaded from the microcontroller’s GPIOs to a PCA9685 16-channel, 12-bit PWM controller communicating over a 400 kHz Fast-Mode I2C bus.

The software architecture is executed across both Xtensa LX6 cores using FreeRTOS. Core 1 is dedicated to a deterministic, real-time 25 Hz (40 ms) locomotion loop running an analytical, closed-form 3-DOF inverse kinematics solver with coordinate yaw frame normalization, stance-phase linear progression, and swing-phase parabolic 3D ground clearance trajectory generation (30 mm lift). Core 0 simultaneously handles asynchronous background services, including an embedded HTTP web server, an emulated EEPROM parameter persistence module, OLED diagnostic rendering, and an ultra-low-overhead binary WebSocket teleoperation server running at 20 Hz. The web interface features an HTML5 touch-driven dual-joystick HUD and seven integrated gait presets (Walk, Run, Sit, Dance, Walk Backwards, Side Step Right, and Side Step Left) that decouple complex kinematics offsets to the browser runtime.

Experimental evaluations demonstrate robust deterministic execution, maintaining the main control loop execution time within $3.8\,\text{ms}$ to $4.2\,\text{ms}$ (less than 11% of the 40 ms scheduling budget), with zero I2C bus lockups following the resolution of device address collisions. The quadruped achieves stable forward locomotion at $0.18\,\text{m/s}$ with reliable wireless teleoperation over Wi-Fi, providing an extensible, accessible platform for research and higher education in embedded robotics.

**Keywords:** Quadruped Robotics, ESP32, Inverse Kinematics (IK), FreeRTOS, PCA9685, 12-DOF, Trot Gait, Binary WebSockets, Embedded Systems, Power Electronics.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# TABLE OF CONTENTS {.unnumbered}

- **Candidate’s Declaration**
- **Certificate**
- **Acknowledgement**
- **Abstract**
- **List of Figures**
- **List of Tables**
- **Chapter 1: Introduction**
  - 1.1 Introduction of the Project
  - 1.2 Problem Statement
  - 1.3 Objectives of the Project
  - 1.4 Learning from the Project
- **Chapter 2: Literature Review / Related Work**
  - 2.1 Related Studies and Existing Systems
    - 2.1.1 Evolution of Legged Locomotion and Quadruped Robotics
    - 2.1.2 Open-Source and Educational Robotic Platforms
    - 2.1.3 Architectural Critique of Prior ESP32 Quadruped Implementations
    - 2.1.4 Kinematics in Legged Locomotion: Analytical vs. Numerical Methods
    - 2.1.5 Biomimetic Gait Taxonomies and Stability Margins
    - 2.1.6 Wireless Teleoperation Protocols in Mobile Robotics
    - 2.1.7 Comprehensive Comparative Matrix of Quadruped Platforms
- **Chapter 3: Methodology**
  - 3.1 System/Model Architecture
    - 3.1.1 Tiered Hierarchical Architecture
    - 3.1.2 Reference Coordinate Frames and Spatial Conventions
    - 3.1.3 FreeRTOS Dual-Core Concurrency Model
    - 3.1.4 Mutex-Guarded I2C Resource Arbitration
  - 3.2 Dataset / Data Collection
    - 3.2.1 Actuator Electromechanical Profiling
    - 3.2.2 Mechanical Geometry and Kinematic Parameter Collection
    - 3.2.3 I2C Bus Transmission and Timing Datasets
    - 3.2.4 Telemetry and Network Latency Profiling
  - 3.3 Tools and Technologies Used
    - 3.3.1 Hardware Components and Specifications
    - 3.3.2 Embedded Software Toolchain and Frameworks
    - 3.3.3 Frontend Web Technologies and Asset Build Pipeline
    - 3.3.4 Testing and Diagnostic Instrumentation
  - 3.4 Algorithms / Techniques Implemented
    - 3.4.1 Closed-Form Analytical Inverse Kinematics Derivation
    - 3.4.2 Trajectory Generation and Two-Phase Diagonal Trot Gait Engine
    - 3.4.3 High-Efficiency Hardware Abstraction Layer (HAL) Mapping
    - 3.4.4 Communication Heartbeat Watchdog and Failsafe Algorithm
- **Chapter 4: Implementation**
  - 4.1 System Design
    - 4.1.1 Mechanical Linkage and 3D Printed Chassis Assembly
    - 4.1.2 Electrical Power Distribution and Signal Interconnections
    - 4.1.3 Object-Oriented Software Architecture
  - 4.2 Module Description
    - 4.2.1 Main Application Core Orchestrator (`robot_dog_esp32.ino`)
    - 4.2.2 Parametric Configuration Headers (`config.h` & `config_small.h`)
    - 4.2.3 Kinematic Calculation Engine (`IK_simple.h` / `.cpp.inc`)
    - 4.2.4 Gait Scheduling and State Machine Engine (`gait.h` / `.cpp.inc`)
    - 4.2.5 3D Cartesian Trajectory Interpolator (`transition.h` / `.cpp.inc`)
    - 4.2.6 Predictive Kinematic Planner (`planner.h` / `.cpp.inc`)
    - 4.2.7 Center-of-Mass Balance Evaluation (`balance.h` / `.cpp.inc`)
    - 4.2.8 PCA9685 Hardware Abstraction Driver (`HAL_PCA9685.ino`)
    - 4.2.9 Web Server and WebSocket Network Engine (`webServer.ino`)
    - 4.2.10 Binary Packet Parsing and Serialization (`packagesProcess.ino`)
    - 4.2.11 Watchdog Failsafe Monitor (`failsafe.ino`)
    - 4.2.12 EEPROM Settings and Calibration Persistence (`settings.ino`)
    - 4.2.13 OLED Diagnostic Telemetry Subsystem (`display.cpp.inc`)
    - 4.2.14 Interactive Command-Line Serial Interface (`cli.ino`)
  - 4.3 Flowcharts and System Diagrams
  - 4.4 Development Process (Frontend and Backend)
    - 4.4.1 Backend Firmware Evolution and Root-Cause Debugging
    - 4.4.2 Frontend Web Pipeline Modernization and Teleoperation Architecture
- **Chapter 5: Results and Discussion**
  - 5.1 Experimental Setup
  - 5.2 Evaluation Metrics
  - 5.3 Results Analysis
    - 5.3.1 Electrical Power Performance and Voltage Stability
    - 5.3.2 Real-Time Control Loop Determinism and Jitter Analysis
    - 5.3.3 I2C Bus Concurrency and Mutex Performance
    - 5.3.4 Locomotion Velocity, Stride Dynamics, and Physical Stability
    - 5.3.5 Wireless Teleoperation Latency and Packet Throughput
- **Chapter 6: Conclusion and Future Work**
  - 6.1 Conclusion
  - 6.2 Limitations
  - 6.3 Future Scope
- **References**
- **Appendix A: Pinout Mapping and Interconnection Matrix**
- **Appendix B: Firmware Configuration Parameters**
- **Appendix C: WebSocket Binary Packet Specification**
- **Appendix D: Calibration and Trim Tuning Procedure**

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# LIST OF FIGURES {.unnumbered}

| Figure Number | Figure Title | Page Reference |
| :--- | :--- | :--- |
| **Figure 1** | System Hardware, Firmware, and Software Architecture Block Diagram | Chapter 4 |
| **Figure 2** | Electrical Power Distribution and Signal Interconnection Schematic | Chapter 4 |
| **Figure 3** | Quadruped Leg Linkage Geometry, Coordinate Frames, and Kinematic Triangle | Chapter 3 |
| **Figure 4** | Two-Phase Diagonal Trot Gait Timing and State Machine Diagram | Chapter 3 |
| **Figure 5** | FreeRTOS Dual-Core Task Scheduling Pipeline and Mutex Arbitration Flow | Chapter 3 |
| **Figure 6** | Binary WebSocket Telemetry and Motion Command Packet Bitwise Structures | Chapter 4 |
| **Figure 7** | Fully Assembled ESP32 Quadruped Robot Dog Prototype (Isometric View) | Chapter 4 |
| **Figure 8** | Power Regulation Stage, High-Power Buck Converter, and Internal Wiring | Chapter 4 |
| **Figure 9** | Detailed Close-Up of 3-DOF Mechanical Leg Joint and Servo Horn Coupling | Chapter 4 |
| **Figure 10** | Embedded Web Teleoperation GUI with Virtual Joysticks and 7 Gait Presets | Chapter 4 |
| **Figure 11** | Oscilloscope Trace of 5.5V Servo Supply Rail under Multi-Joint Acceleration | Chapter 5 |
| **Figure 12** | Core 1 Real-Time Loop Execution Time Distribution Histogram | Chapter 5 |
| **Figure 13** | Stride Displacement vs. Time Profile in Forward Trot Gait | Chapter 5 |
| **Figure 14** | Network Round-Trip Latency Comparison: Binary WebSocket vs. HTTP REST | Chapter 5 |

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# LIST OF TABLES {.unnumbered}

| Table Number | Table Title | Page Reference |
| :--- | :--- | :--- |
| **Table 1** | Comparative Analysis of Prominent Quadruped Robotics Platforms | Chapter 2 |
| **Table 2** | Complete Bill of Materials (BOM) and Component Specifications | Chapter 3 |
| **Table 3** | TowerPro MG90S Micro Servo Mechanical and Electrical Specifications | Chapter 3 |
| **Table 4** | Geometric Parameters, Link Lengths, and Body Anchor Coordinates | Chapter 3 |
| **Table 5** | Default Foot Targets and Inverse Sign Configuration per Leg | Chapter 3 |
| **Table 6** | PCA9685 16-Channel PWM Channel Allocation and Joint Mapping | Chapter 4 |
| **Table 7** | EEPROM Emulation Non-Volatile Memory Mapping Configuration | Chapter 4 |
| **Table 8** | Embedded Web Server Gait Preset Parameters and Vector Offsets | Chapter 4 |
| **Table 9** | Electrical Power Supply Performance: 300W Buck Converter vs. Mini360 | Chapter 5 |
| **Table 10** | Execution Timing Profile of Firmware Subroutines on Core 1 | Chapter 5 |
| **Table 11** | I2C Transaction Duration Benchmarks at 100 kHz vs. 400 kHz Fast Mode | Chapter 5 |
| **Table 12** | Locomotion Velocity and Stride Characterization across Gait Presets | Chapter 5 |
| **Table 13** | Network Latency and Throughput across Operating Modes | Chapter 5 |
| **Table 14** | Master Pinout and Electrical Interconnection Matrix | Appendix A |
| **Table 15** | Key Firmware Configuration Constants in `config.h` | Appendix B |

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```
"""
