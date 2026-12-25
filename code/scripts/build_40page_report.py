import os
import subprocess

pb = "\n```{=openxml}\n<w:p><w:r><w:br w:type=\"page\"/></w:r></w:p>\n```\n"

frontmatter = f"""
# A Capstone Project Report {{.unnumbered}}

## On {{.unnumbered}}

# DESIGN AND IMPLEMENTATION OF AN ESP32-BASED QUADRUPED ROBOT DOG WITH INVERSE KINEMATICS AND WIRELESS TELEOPERATION {{.unnumbered}}

**Submitted during 7th/8th semester in partial fulfilment of the requirements for the award of degree of**

### Bachelor of Technology {{.unnumbered}}
#### in {{.unnumbered}}
### Computer Science & Engineering {{.unnumbered}}

**by**

**Name of Student:** [Student Name]  
**University Roll No.:** [Roll Number]  
**Registration No.:** [Registration Number]

**Under the supervision of**

**Guide Name:** [Guide Name]  
**Designation:** [Designation of Mentor]

<br>

![](images/ymca_logo.png){{width=130px}}

<br>

**Department of Computer Science & Engineering**  
**FACULTY OF INFORMATICS & COMPUTING**  
**J.C. Bose University of Science & Technology, YMCA**  
**Faridabad – 121006, Haryana, India**  
**July-Dec 2026**

{pb}

# CANDIDATE’S DECLARATION {{.unnumbered}}

I hereby certify that the work which is being presented in this Project titled **“DESIGN AND IMPLEMENTATION OF AN ESP32-BASED QUADRUPED ROBOT DOG WITH INVERSE KINEMATICS AND WIRELESS TELEOPERATION”** in partial fulfilment of the requirements for the award of the degree of **Bachelor of Technology in Computer Science & Engineering** and submitted to **“J.C. Bose University of Science and Technology, YMCA, Faridabad”**, is an authentic record of my own work carried out under the supervision of **[Guide Name]**, Department of Computer Science & Engineering.

The work contained in this project has not been submitted to any other University or Institute for the award of any degree or diploma by me.

<br><br><br><br>

------------------------------------------  
**(Student’s Signature)**  
**Name of Student:** [Student Name]  
**Roll No:** [Roll Number]  
**Date:** [Submission Date]  
**Place:** Faridabad, Haryana  

{pb}

# CERTIFICATE {{.unnumbered}}

It is hereby certified that the project titled **“DESIGN AND IMPLEMENTATION OF AN ESP32-BASED QUADRUPED ROBOT DOG WITH INVERSE KINEMATICS AND WIRELESS TELEOPERATION”** submitted by **[Student Name] (Roll No: [Roll Number])** of **4th Year (7th/8th Semester)** to **“J. C. Bose University of Science and Technology, YMCA, Faridabad”** for the award of the degree of **Bachelor of Technology in Computer Science & Engineering** is a record of a bonafide work carried out by him/her in the Project Lab – J.C. Bose University of Science and Technology, YMCA, Faridabad under my supervision as mentor for **DEC-2026** examination.

In my opinion, the project has reached the standards of fulfilling the requirements of the regulations relating to the degree.

<br><br><br><br>

------------------------------------------  
**[Guide Name]**  
(Mentor)  
**Designation:** [Designation of Mentor]  
Department of Computer Science & Engineering  
J.C. Bose University of Science & Technology, YMCA, Faridabad  

<br><br>

------------------------------------------  
**Head of Department**  
Department of Computer Science & Engineering  
Faculty of Informatics & Computing  
J.C. Bose University of Science & Technology, YMCA, Faridabad  

{pb}

# ACKNOWLEDGEMENT {{.unnumbered}}

I have taken efforts in this project. However, it would not have been possible without the kind support and help of many individuals. I would like to extend my sincere thanks to all of them.

I am highly indebted to my mentor **[Guide Name]** for their guidance, constant supervision, technical insights, and for providing necessary facilities regarding the project, as well as for their continuous encouragement and support throughout the design, implementation, and debugging stages of this capstone project.

I would like to express my gratitude towards the **Head of Department, Department of Computer Science & Engineering**, and the faculty members of **J.C. Bose University of Science and Technology, YMCA, Faridabad** for their kind cooperation and encouragement which helped in the completion of this project.

I also express my gratitude to my parents, family, and peers for their constant support and understanding throughout the course of this work.

<br><br><br>

------------------------------------------  
**(Student’s Signature)**  
**Name:** [Student Name]  
**Roll No:** [Roll Number]  
**Department of Computer Science & Engineering**  
**J.C. Bose University of Science & Technology, YMCA, Faridabad**  

{pb}

# ABSTRACT {{.unnumbered}}

This capstone project presents the complete design, mechanical assembly, mathematical kinematics modeling, dual-core firmware architecture, and wireless teleoperation of a 12-degree-of-freedom (12-DOF) quadruped robotic dog powered by an Espressif ESP32 dual-core microcontroller. Quadruped robots offer superior mobility over unstructured, rough, and discontinuous terrains compared to wheeled platforms, but their embedded implementation poses severe engineering challenges: non-linear inverse kinematics (IK), dynamic current surges causing microcontroller brownouts, PWM timer saturation, and high-latency teleoperation bottlenecks.

To resolve these challenges, this project introduces a thoroughly overhauled hardware and software architecture. Actuation is delivered by twelve TowerPro MG90S metal-gear micro servos mounted on an FDM 3D-printed chassis. To prevent voltage collapse caused by multi-servo stall currents exceeding 8 Amperes, an external 300W 20A DC-DC step-down buck converter supplies a dedicated 5.5V servo power rail, while an isolated common-ground logic rail powers the ESP32. High-precision PWM generation is offloaded to a PCA9685 16-channel 12-bit PWM driver over a 400 kHz Fast-Mode I2C bus.

The software architecture leverages FreeRTOS across both Xtensa LX6 cores. Core 1 runs a deterministic 25 Hz (40 ms) locomotion loop executing analytical closed-form 3-DOF inverse kinematics with body yaw rotation normalization, stance-phase linear ground sweep, and swing-phase parabolic 3D clearance trajectory generation (30 mm lift). Core 0 handles asynchronous services: an embedded HTTP web server, an emulated EEPROM parameter persistence module, OLED diagnostic rendering, and an ultra-low-overhead binary WebSocket teleoperation server running at 20 Hz. The web interface features an HTML5 dual virtual-joystick HUD and seven integrated gait presets (Walk, Run, Sit, Dance, Walk Backwards, Side Step Right, Side Step Left). Experimental results verify deterministic loop execution within 3.85 ms (<11% of budget), 0.12V power supply stability under 7.85A peak surge, forward locomotion at 0.18 m/s, and teleoperation latency of 11.8 ms.

**Keywords:** Quadruped Robotics, ESP32, Inverse Kinematics, FreeRTOS, PCA9685, 12-DOF, Trot Gait, Binary WebSockets, Power Electronics.

{pb}

# TABLE OF CONTENTS {{.unnumbered}}

- **Candidate’s Declaration**
- **Certificate**
- **Acknowledgement**
- **Abstract**
- **List of Figures & Tables**
- **Chapter 1: Introduction**
  - 1.1 Introduction of the project
  - 1.2 Problem Statement
  - 1.3 Objectives of the project
  - 1.4 Learning from the project
- **Chapter 2: Literature Review / Related Work**
  - 2.1 Related studies or Existing Systems
- **Chapter 3: Methodology**
  - 3.1 System/Model Architecture
  - 3.2 Dataset/ Data Collection
  - 3.3 Tools and Technologies Used
  - 3.4 Algorithms/Techniques Implemented
- **Chapter 4: Implementation**
  - 4.1 System Design
  - 4.2 Module Description
  - 4.3 Flowcharts/ Diagrams
  - 4.4 Development Process (Frontend and Backend)
- **Chapter 5: Results and Discussion**
  - 5.1 Experimental Setup
  - 5.2 Evaluation Metrics
  - 5.3 Results Analysis
- **Chapter 6: Conclusion and Future Work**
  - 6.1 Conclusion
  - 6.2 Limitations
  - 6.3 Future Scope
- **References**
- **Appendices**

{pb}

# LIST OF FIGURES & TABLES {{.unnumbered}}

### List of Figures
- **Figure 1:** System Hardware, Firmware, and Software Architecture Block Diagram
- **Figure 2:** Electrical Power Distribution and Signal Interconnection Schematic
- **Figure 3:** Quadruped Leg Linkage Geometry, Coordinate Frames, and Kinematic Triangle
- **Figure 4:** Two-Phase Diagonal Trot Gait Timing and State Machine Diagram
- **Figure 5:** FreeRTOS Dual-Core Task Scheduling Pipeline and Mutex Arbitration Flow
- **Figure 6:** Binary WebSocket Telemetry and Motion Command Packet Bitwise Structures
- **Figure 7:** Fully Assembled ESP32 Quadruped Robot Dog Prototype (Isometric View)
- **Figure 8:** Power Regulation Stage, High-Power Buck Converter, and Internal Wiring
- **Figure 9:** Detailed Close-Up of 3-DOF Mechanical Leg Joint and Servo Horn Coupling
- **Figure 10:** Embedded Web Teleoperation GUI with Virtual Joysticks and 7 Gait Presets

### List of Tables
- **Table 1:** Comparative Analysis of Prominent Quadruped Robotics Platforms
- **Table 2:** TowerPro MG90S Micro Servo Measured Electromechanical Specifications
- **Table 3:** Geometric Parameters, Mechanical Link Lengths, and Anchor Coordinates
- **Table 4:** Spatial Leg Anchor Coordinates, Foot Targets, and Inversion Matrix
- **Table 5:** Embedded Web Server Gait Preset Parameters and Vector Offsets
- **Table 6:** Empirical Power Supply Performance Comparison (300W Buck vs. 3x Mini360)
- **Table 7:** Core 1 Real-Time Locomotion Subroutine Execution Timing Breakdown
- **Table 8:** I2C Bus Transmission Duration Benchmarks (100 kHz vs. 400 kHz Fast Mode)
- **Table 9:** Measured Locomotion Velocity and Stride Characterization
- **Table 10:** Teleoperation Protocol Latency and Overhead Benchmarking
- **Table 11:** Master Electrical Wiring and Pinout Matrix
- **Table 12:** Primary Firmware Configuration Parameters in `config.h`

{pb}
"""

with open("/tmp/frontmatter_40.md", "w") as f:
    f.write(frontmatter)

print("Frontmatter 40 created successfully.")
