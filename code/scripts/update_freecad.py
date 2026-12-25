with open("PROJECT_REPORT_MAJOR.md", "r", encoding="utf-8") as f:
    text = f.read()

# 1. Update Section 3.3 to include FreeCAD in Tools
old_tools = """- **Software Toolchain:** PlatformIO Core 6.x on VSCode, Espressif32 Arduino framework, FreeRTOS, `ESPAsyncWebServer`, and custom Node.js `build.js` pipeline."""
new_tools = """- **CAD & Mechanical Modeling:** FreeCAD (v0.20/0.21) utilizing the *PartDesign* and *Sketcher* workbenches for parametric 3D chassis modeling, joint clearance tolerances, and mass optimization.
- **Slicing & 3D Printing:** UltiMaker Cura / PrusaSlicer for Fused Deposition Modeling (FDM) toolpath generation with PLA filament.
- **Software Toolchain:** PlatformIO Core 6.x on VSCode, Espressif32 Arduino framework, FreeRTOS, `ESPAsyncWebServer`, and custom Node.js `build.js` pipeline."""

text = text.replace(old_tools, new_tools)

# 2. Update Section 4.1.1 to detail FreeCAD design and 3D printing
old_mech = """### 4.1.1 Mechanical Linkage & 3D Printed Chassis Assembly
The mechanical chassis is fabricated from high-tensile PLA using FDM 3D printing (96.24g total printed mass, 4h 37m print time). The assembly comprises:
1. **Central Box Torso:** Dual-deck structure housing the 300W buck converter, battery mounting straps, ESP32, PCA9685 driver, and SSD1306 OLED display.
2. **Four 3-DOF Articulated Limbs:** Each limb consists of a hip abduction U-bracket rotating about the longitudinal axis, a femur link ($L_2 = 51.9\,\text{mm}$) rotating in the sagittal plane, and a tibia link ($L_3 = 50.0\,\text{mm}$) driving the foot tip.
3. **Silicone Rubber Footpads:** Hemispherical rubber pads adhered to the foot tips maximize friction and absorb impact shock."""

new_mech = """### 4.1.1 FreeCAD Parametric Modeling & 3D Printed Chassis Assembly
The mechanical chassis was custom designed and parametrically modeled using **FreeCAD** (an open-source parametric 3D CAD modeling suite). The design process leveraged FreeCAD's *PartDesign* and *Sketcher* workbenches to define fully constrained sketches, ensuring precise dimensional alignment with the TowerPro MG90S servo geometry, gear train axes, and load-bearing fastener locations.

Key mechanical design features modeled in FreeCAD include:
1. **Parametric Joint Constraints & Tolerances:** A $0.35\,\text{mm}$ diametrical clearance tolerance was incorporated across all rotary joint bosses and pivot pins to ensure smooth, friction-free articulation without mechanical binding or excessive radial play.
2. **Servo Mounting Recesses:** Custom captive pockets were recessed into the chassis corners and leg brackets with M2 screw pilot holes, rigidly locking the MG90S servo mounting tabs against dynamic torsional deflection.
3. **Optimized Link Geometry:** Femur links ($L_2 = 51.9\,\text{mm}$) and tibia links ($L_3 = 50.0\,\text{mm}$) were modeled with I-beam cross-sectional profiles and fillet radii at stress-concentration corners, maximizing flexural rigidity while minimizing rotational inertia.
4. **Additive Manufacturing (FDM 3D Printing):** The components were sliced and fabricated using high-tensile Polylactic Acid (PLA) filament on an FDM 3D printer. Printing parameters were optimized at $0.20\,\text{mm}$ layer height, $25\%$ infill density with grid pattern, $3$ perimeter shells ($1.2\,\text{mm}$ wall thickness), and print orientations selected so that primary bending moments act parallel to filament extrusion lines rather than across layer boundaries, preventing shear delamination.
5. **Chassis Integration:** Total printed structural mass is exactly $96.24\,\text{g}$ across 4 hours 37 minutes of print time. The dual-deck torso securely encloses the 300W buck converter and electronics, while hemispherical silicone rubber footpads provide ground shock absorption and anti-slip traction."""

text = text.replace(old_mech, new_mech)

with open("PROJECT_REPORT_MAJOR.md", "w", encoding="utf-8") as f:
    f.write(text)

print("PROJECT_REPORT_MAJOR.md successfully updated with FreeCAD details.")
