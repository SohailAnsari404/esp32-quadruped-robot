import os
import math
from PIL import Image, ImageDraw, ImageFont

os.makedirs('images', exist_ok=True)

font_path_bold = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
font_path_reg = '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'

def get_fonts(size):
    return (
        ImageFont.truetype(font_path_bold, size),
        ImageFont.truetype(font_path_reg, size)
    )

# 1. YMCA Logo
def create_ymca_logo():
    w, h = 600, 600
    img = Image.new('RGBA', (w, h), (255, 255, 255, 0))
    draw = ImageDraw.Draw(img)
    cx, cy = 300, 270
    
    # Outer cogwheel gear in red
    gear_r_outer = 220
    gear_r_inner = 185
    teeth = 24
    gear_points = []
    for i in range(teeth * 2):
        angle = i * (2 * math.pi / (teeth * 2))
        r = gear_r_outer if (i % 2 == 0) else gear_r_inner
        gx = cx + r * math.cos(angle)
        gy = cy + r * math.sin(angle)
        gear_points.append((gx, gy))
    draw.polygon(gear_points, fill=(185, 28, 28, 255))
    
    # Blue inner circle
    draw.ellipse([cx - 165, cy - 165, cx + 165, cy + 165], fill=(29, 78, 216, 255), outline=(150, 0, 0), width=4)
    # White ring
    draw.ellipse([cx - 130, cy - 130, cx + 130, cy + 130], fill=(255, 255, 255, 255), outline=(29, 78, 216, 255), width=3)
    
    # Inverted Triangle (YMCA triangle)
    tri_r = 110
    tri_pts = [
        (cx, cy + tri_r),
        (cx - tri_r * math.cos(math.pi/6), cy - tri_r * math.sin(math.pi/6)),
        (cx + tri_r * math.cos(math.pi/6), cy - tri_r * math.sin(math.pi/6))
    ]
    draw.polygon(tri_pts, outline=(185, 28, 28, 255), fill=(254, 242, 242, 255), width=4)
    
    # Central symbolic anvil / beaker
    draw.rectangle([cx - 20, cy - 50, cx + 20, cy + 30], fill=(71, 85, 105, 255))
    draw.polygon([(cx - 20, cy - 50), (cx + 20, cy - 50), (cx, cy - 75)], fill=(71, 85, 105, 255))
    draw.line([cx - 60, cy, cx + 60, cy], fill=(30, 41, 59, 255), width=6)
    draw.ellipse([cx - 65, cy - 8, cx - 49, cy + 8], fill=(30, 41, 59, 255))
    draw.ellipse([cx + 49, cy - 8, cx + 65, cy + 8], fill=(30, 41, 59, 255))
    
    # Ribbon at bottom with text "FARIDABAD HARYANA"
    draw.rectangle([cx - 120, cy + 80, cx + 120, cy + 105], fill=(185, 28, 28, 255), outline=(255, 255, 255, 255), width=2)
    f_sub, _ = get_fonts(14)
    draw.text((cx - 85, cy + 85), "FARIDABAD  HARYANA", fill=(255, 255, 255, 255), font=f_sub)
    
    # Motto banner at bottom: "विद्या परम् भूषणम्"
    draw.rectangle([cx - 140, cy + 200, cx + 140, cy + 245], fill=(254, 240, 138, 255), outline=(185, 28, 28, 255), width=3)
    f_dev, _ = get_fonts(18)
    draw.text((cx - 80, cy + 210), "विद्या परम् भूषणम्", fill=(185, 28, 28, 255), font=f_dev)
    
    # University circular text
    f_uni, _ = get_fonts(13)
    draw.text((cx - 120, cy - 150), "J.C. BOSE UST, YMCA", fill=(255, 255, 255, 255), font=f_uni)
    
    img.save('images/ymca_logo.png')
    print("ymca_logo.png created")

# 2. System Architecture Block Diagram
def create_system_arch():
    w, h = 1200, 750
    img = Image.new('RGB', (w, h), (248, 250, 252))
    draw = ImageDraw.Draw(img)
    f_title, _ = get_fonts(24)
    f_h1, f_p = get_fonts(16)
    f_sub, _ = get_fonts(13)
    
    # Title
    draw.text((360, 25), "SYSTEM HARDWARE AND SOFTWARE ARCHITECTURE", fill=(15, 23, 42), font=f_title)
    
    # Client Tier
    draw.rounded_rectangle([50, 100, 320, 680], radius=12, fill=(238, 242, 255), outline=(99, 102, 241), width=3)
    draw.text((70, 120), "CLIENT CONTROL TIER", fill=(67, 56, 202), font=f_h1)
    
    draw.rounded_rectangle([70, 160, 300, 270], radius=8, fill=(255, 255, 255), outline=(199, 210, 254), width=2)
    draw.text((85, 175), "Browser Web Application", fill=(30, 41, 59), font=f_h1)
    draw.text((85, 205), "- HTML5 Canvas Dual Joysticks", fill=(71, 85, 105), font=f_p)
    draw.text((85, 225), "- 7 Gait Preset Mode Buttons", fill=(71, 85, 105), font=f_p)
    draw.text((85, 245), "- Real-time Telemetry HUD Display", fill=(71, 85, 105), font=f_p)
    
    draw.rounded_rectangle([70, 290, 300, 400], radius=8, fill=(255, 255, 255), outline=(199, 210, 254), width=2)
    draw.text((85, 305), "WebSocket Client (s.js)", fill=(30, 41, 59), font=f_h1)
    draw.text((85, 335), "- Binary Protocol ('arraybuffer')", fill=(71, 85, 105), font=f_p)
    draw.text((85, 355), "- 50 ms Motion Interval Loop", fill=(71, 85, 105), font=f_p)
    draw.text((85, 375), "- Automatic Failsafe on Blur/Hide", fill=(71, 85, 105), font=f_p)
    
    draw.rounded_rectangle([70, 420, 300, 520], radius=8, fill=(255, 255, 255), outline=(199, 210, 254), width=2)
    draw.text((85, 435), "Embedded Asset Delivery", fill=(30, 41, 59), font=f_h1)
    draw.text((85, 465), "- Minified & Gzipped HTML/JS", fill=(71, 85, 105), font=f_p)
    draw.text((85, 485), "- Zero external CDN dependencies", fill=(71, 85, 105), font=f_p)
    
    # Wireless Bridge
    draw.line([320, 215, 420, 215], fill=(79, 70, 229), width=3)
    draw.line([320, 345, 420, 345], fill=(79, 70, 229), width=3)
    draw.text((330, 195), "HTTP Port 80", fill=(79, 70, 229), font=f_sub)
    draw.text((335, 325), "WS /ws (50ms)", fill=(79, 70, 229), font=f_sub)
    
    # Microcontroller Tier (ESP32)
    draw.rounded_rectangle([420, 100, 800, 680], radius=12, fill=(240, 253, 244), outline=(34, 197, 94), width=3)
    draw.text((440, 120), "ESP32 CONTROLLER TIER (Dual Core)", fill=(21, 128, 61), font=f_h1)
    
    # Core 0
    draw.rounded_rectangle([440, 160, 780, 350], radius=8, fill=(255, 255, 255), outline=(187, 247, 208), width=2)
    draw.text((455, 175), "Core 0: Network & Services (100 ms)", fill=(22, 101, 52), font=f_h1)
    draw.text((455, 205), "* ESPAsyncWebServer (Static HTTP /)", fill=(71, 85, 105), font=f_p)
    draw.text((455, 225), "* AsyncWebSocket Server (/ws Binary)", fill=(71, 85, 105), font=f_p)
    draw.text((455, 245), "* Binary Packet Parser (pMove, pTelemetry)", fill=(71, 85, 105), font=f_p)
    draw.text((455, 265), "* SSD1306 OLED Framebuffer Display", fill=(71, 85, 105), font=f_p)
    draw.text((455, 285), "* Serial CLI Debugger & Settings EEPROM", fill=(71, 85, 105), font=f_p)
    draw.text((455, 305), "* Mutex-Guarded I2C Acquisition", fill=(71, 85, 105), font=f_p)
    
    # Core 1
    draw.rounded_rectangle([440, 370, 780, 650], radius=8, fill=(255, 255, 255), outline=(187, 247, 208), width=2)
    draw.text((455, 385), "Core 1: Real-Time Locomotion Loop (40 ms)", fill=(22, 101, 52), font=f_h1)
    draw.text((455, 415), "* Watchdog Failsafe Monitor (FS_WS_count)", fill=(71, 85, 105), font=f_p)
    draw.text((455, 435), "* Diagonal Trot Gait Engine (2-Phase Cycle)", fill=(71, 85, 105), font=f_p)
    draw.text((455, 455), "* Stance Linear & Swing Parabolic Trajectory", fill=(71, 85, 105), font=f_p)
    draw.text((455, 475), "* 12-DOF Analytical Inverse Kinematics (IK)", fill=(71, 85, 105), font=f_p)
    draw.text((455, 495), "* Body Yaw Rotation Frame Transformations", fill=(71, 85, 105), font=f_p)
    draw.text((455, 515), "* Hardware Abstraction: Ratio, Invert, Trim", fill=(71, 85, 105), font=f_p)
    draw.text((455, 535), "* I2C Mutex Lock -> PCA9685 PWM Registers", fill=(71, 85, 105), font=f_p)
    
    # I2C Bus Connection
    draw.line([800, 480, 880, 480], fill=(220, 38, 38), width=3)
    draw.text((810, 455), "I2C Bus", fill=(220, 38, 38), font=f_sub)
    draw.text((805, 490), "400 kHz (0x40)", fill=(220, 38, 38), font=f_sub)
    
    # Actuator & Power Tier
    draw.rounded_rectangle([880, 100, 1160, 680], radius=12, fill=(254, 242, 242), outline=(239, 68, 68), width=3)
    draw.text((900, 120), "ACTUATOR & POWER TIER", fill=(185, 28, 28), font=f_h1)
    
    draw.rounded_rectangle([900, 160, 1140, 290], radius=8, fill=(255, 255, 255), outline=(254, 202, 202), width=2)
    draw.text((915, 175), "Power Distribution", fill=(153, 27, 27), font=f_h1)
    draw.text((915, 205), "- 7.4V/11.1V LiPo Battery", fill=(71, 85, 105), font=f_p)
    draw.text((915, 225), "- 300W 20A DC-DC Buck", fill=(71, 85, 105), font=f_p)
    draw.text((915, 245), "- Stable 5.5V High Current Rail", fill=(71, 85, 105), font=f_p)
    draw.text((915, 265), "- Isolated ESP32 3.3V Logic", fill=(71, 85, 105), font=f_p)
    
    draw.rounded_rectangle([900, 310, 1140, 460], radius=8, fill=(255, 255, 255), outline=(254, 202, 202), width=2)
    draw.text((915, 325), "PCA9685 PWM Driver", fill=(153, 27, 27), font=f_h1)
    draw.text((915, 355), "- 16-Channel 12-bit Resolution", fill=(71, 85, 105), font=f_p)
    draw.text((915, 375), "- Hardware PWM Offloading", fill=(71, 85, 105), font=f_p)
    draw.text((915, 395), "- Configured 50Hz / 330Hz", fill=(71, 85, 105), font=f_p)
    draw.text((915, 415), "- Prescale Ticks Cached", fill=(71, 85, 105), font=f_p)
    draw.text((915, 435), "- Channels 0-14 Mapped", fill=(71, 85, 105), font=f_p)
    
    draw.rounded_rectangle([900, 480, 1140, 650], radius=8, fill=(255, 255, 255), outline=(254, 202, 202), width=2)
    draw.text((915, 495), "12x MG90S Micro Servos", fill=(153, 27, 27), font=f_h1)
    draw.text((915, 525), "- Left Front (Ch 0, 1, 2)", fill=(71, 85, 105), font=f_p)
    draw.text((915, 545), "- Right Front (Ch 4, 5, 6)", fill=(71, 85, 105), font=f_p)
    draw.text((915, 565), "- Left Hind (Ch 8, 9, 10)", fill=(71, 85, 105), font=f_p)
    draw.text((915, 585), "- Right Hind (Ch 12, 13, 14)", fill=(71, 85, 105), font=f_p)
    draw.text((915, 605), "- 2:1 Mechanical Gear Ratios", fill=(71, 85, 105), font=f_p)
    
    img.save('images/fig1_system_architecture.png')
    print("fig1_system_architecture.png created")

# 3. Electrical Power Schematic
def create_electrical_schematic():
    w, h = 1100, 650
    img = Image.new('RGB', (w, h), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    f_title, _ = get_fonts(22)
    f_h1, f_p = get_fonts(15)
    f_sub, _ = get_fonts(12)
    
    draw.text((320, 20), "ELECTRICAL POWER AND SIGNAL DISTRIBUTION SCHEMATIC", fill=(15, 23, 42), font=f_title)
    
    # Battery block
    draw.rectangle([50, 120, 200, 240], fill=(254, 243, 199), outline=(217, 119, 6), width=3)
    draw.text((70, 140), "LiPo Battery", fill=(180, 83, 9), font=f_h1)
    draw.text((70, 170), "2S / 3S (7.4V - 11.1V)", fill=(71, 85, 105), font=f_p)
    draw.text((70, 195), "High-C Discharge", fill=(71, 85, 105), font=f_p)
    
    # 300W 20A Buck Converter
    draw.rectangle([300, 100, 520, 260], fill=(254, 226, 226), outline=(220, 38, 38), width=3)
    draw.text((320, 120), "300W 20A DC-DC Buck", fill=(185, 28, 28), font=f_h1)
    draw.text((320, 150), "Step-Down Regulator", fill=(185, 28, 28), font=f_p)
    draw.text((320, 180), "Vin: 7.4V - 11.1V", fill=(71, 85, 105), font=f_p)
    draw.text((320, 205), "Vout: 5.5V Stable", fill=(71, 85, 105), font=f_p)
    draw.text((320, 230), "Iout(max): 20A Continuous", fill=(71, 85, 105), font=f_p)
    
    # Battery to Buck wiring
    draw.line([200, 150, 300, 150], fill=(220, 38, 38), width=4) # V+
    draw.text((230, 130), "V_BAT (+)", fill=(220, 38, 38), font=f_sub)
    draw.line([200, 210, 300, 210], fill=(30, 41, 59), width=4) # GND
    draw.text((235, 215), "GND (-)", fill=(30, 41, 59), font=f_sub)
    
    # ESP32 Microcontroller
    draw.rectangle([300, 360, 520, 580], fill=(240, 253, 244), outline=(22, 163, 74), width=3)
    draw.text((340, 380), "ESP32 DevKit V1", fill=(21, 128, 61), font=f_h1)
    draw.text((320, 415), "Onboard LDO Regulator", fill=(71, 85, 105), font=f_p)
    draw.text((320, 440), "Vin (5V pin) -> 3.3V Logic", fill=(71, 85, 105), font=f_p)
    draw.text((320, 465), "I2C SDA: GPIO 21", fill=(71, 85, 105), font=f_p)
    draw.text((320, 490), "I2C SCL: GPIO 22", fill=(71, 85, 105), font=f_p)
    draw.text((320, 515), "Clock Rate: 400 kHz", fill=(71, 85, 105), font=f_p)
    draw.text((320, 540), "GND: Common Ground", fill=(71, 85, 105), font=f_p)
    
    # Buck to ESP32 Vin
    draw.line([520, 180, 580, 180], fill=(220, 38, 38), width=4)
    draw.line([580, 180, 580, 420], fill=(220, 38, 38), width=2)
    draw.line([580, 420, 520, 420], fill=(220, 38, 38), width=2)
    draw.text((585, 300), "5.5V Logic Supply", fill=(220, 38, 38), font=f_sub)
    
    # PCA9685 Servo Driver
    draw.rectangle([700, 100, 950, 320], fill=(238, 242, 255), outline=(79, 70, 229), width=3)
    draw.text((730, 120), "PCA9685 PWM Driver", fill=(67, 56, 202), font=f_h1)
    draw.text((720, 150), "VCC (Logic): 3.3V / 5V", fill=(71, 85, 105), font=f_p)
    draw.text((720, 175), "V+ (Servo Power): 5.5V", fill=(220, 38, 38), font=f_p)
    draw.text((720, 200), "I2C Addr: 0x40", fill=(71, 85, 105), font=f_p)
    draw.text((720, 225), "16x 12-Bit PWM Outputs", fill=(71, 85, 105), font=f_p)
    draw.text((720, 250), "Bulk Cap: 1000uF 16V", fill=(71, 85, 105), font=f_p)
    draw.text((720, 275), "Freq: 50Hz / 330Hz", fill=(71, 85, 105), font=f_p)
    
    # Buck to PCA9685 V+ (High Current Rail)
    draw.line([520, 160, 700, 160], fill=(220, 38, 38), width=6)
    draw.text((540, 140), "5.5V HIGH CURRENT RAIL (8-10A Peak)", fill=(220, 38, 38), font=f_h1)
    
    # Common Ground Bus
    draw.line([520, 240, 700, 240], fill=(30, 41, 59), width=5)
    draw.line([600, 240, 600, 560], fill=(30, 41, 59), width=4)
    draw.line([600, 560, 520, 560], fill=(30, 41, 59), width=4)
    draw.text((610, 540), "COMMON GROUND REFERENCE", fill=(30, 41, 59), font=f_sub)
    
    # I2C Bus from ESP32 to PCA9685 & OLED
    draw.line([520, 475, 750, 475], fill=(13, 148, 136), width=3) # SDA
    draw.line([750, 475, 750, 320], fill=(13, 148, 136), width=3)
    draw.text((620, 455), "I2C SDA (GPIO 21)", fill=(13, 148, 136), font=f_sub)
    
    draw.line([520, 500, 780, 500], fill=(2, 132, 199), width=3) # SCL
    draw.line([780, 500, 780, 320], fill=(2, 132, 199), width=3)
    draw.text((620, 505), "I2C SCL (GPIO 22)", fill=(2, 132, 199), font=f_sub)
    
    # Servos Block
    draw.rectangle([700, 400, 1050, 600], fill=(241, 245, 249), outline=(100, 116, 139), width=2)
    draw.text((740, 420), "12x MG90S Metal-Gear Servos", fill=(15, 23, 42), font=f_h1)
    draw.text((720, 450), "LF Leg: PWM Ch 0, 1, 2", fill=(51, 65, 85), font=f_p)
    draw.text((720, 475), "RF Leg: PWM Ch 4, 5, 6", fill=(51, 65, 85), font=f_p)
    draw.text((720, 500), "LH Leg: PWM Ch 8, 9, 10", fill=(51, 65, 85), font=f_p)
    draw.text((720, 525), "RH Leg: PWM Ch 12, 13, 14", fill=(51, 65, 85), font=f_p)
    draw.text((720, 555), "Dedicated 5.5V Servo Power & PWM Signal Lines", fill=(220, 38, 38), font=f_sub)
    
    # PCA9685 to Servos connection
    draw.line([850, 320, 850, 400], fill=(79, 70, 229), width=4)
    draw.text((860, 350), "12x PWM Signal Lines", fill=(79, 70, 229), font=f_sub)
    
    img.save('images/fig2_electrical_power_schematic.png')
    print("fig2_electrical_power_schematic.png created")

# 4. Kinematics Diagram
def create_kinematics_diagram():
    w, h = 1000, 650
    img = Image.new('RGB', (w, h), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    f_title, _ = get_fonts(22)
    f_h1, f_p = get_fonts(15)
    f_sub, _ = get_fonts(12)
    
    draw.text((250, 20), "QUADRUPED LEG GEOMETRY AND INVERSE KINEMATICS", fill=(15, 23, 42), font=f_title)
    
    # Left: X-Z Plane (Abduction/Adduction Alpha)
    draw.text((120, 80), "(A) Front View: X-Z Plane (Angle alpha)", fill=(30, 41, 59), font=f_h1)
    
    ox, oz = 220, 150
    draw.ellipse([ox-10, oz-10, ox+10, oz+10], fill=(220, 38, 38)) # Hip Joint
    draw.text((ox+15, oz-10), "Hip Joint O(0,0,0)", fill=(220, 38, 38), font=f_sub)
    
    # Leg target in XZ
    fx, fz = 100, 380
    draw.line([ox, oz, fx, fz], fill=(37, 99, 235), width=4)
    draw.ellipse([fx-8, fz-8, fx+8, fz+8], fill=(37, 99, 235))
    draw.text((fx-80, fz+10), "Foot Target (lx, lz)", fill=(37, 99, 235), font=f_sub)
    
    # Triangle lines
    draw.line([ox, oz, fx, oz], fill=(148, 163, 184), width=2) # lx
    draw.text((150, oz-20), "lx", fill=(71, 85, 105), font=f_p)
    draw.line([fx, oz, fx, fz], fill=(148, 163, 184), width=2) # lz
    draw.text((fx-25, 260), "lz", fill=(71, 85, 105), font=f_p)
    
    # Hypotenuse q
    draw.text((170, 280), "q = sqrt(lx^2 + lz^2)", fill=(37, 99, 235), font=f_sub)
    draw.text((50, 440), "alpha = pi/2 - asin(lx / q)", fill=(185, 28, 28), font=f_h1)
    
    # Right: Leg Plane (Beta and Gamma)
    draw.text((600, 80), "(B) Leg Sagittal Plane (Angles beta, gamma)", fill=(30, 41, 59), font=f_h1)
    
    hx, hy = 620, 160
    # Hip joint
    draw.ellipse([hx-10, hy-10, hx+10, hy+10], fill=(220, 38, 38))
    draw.text((hx-100, hy-15), "Hip Pivot (O)", fill=(220, 38, 38), font=f_sub)
    
    # Knee joint
    kx, ky = 780, 250
    draw.line([hx, hy, kx, ky], fill=(217, 119, 6), width=5)
    draw.ellipse([kx-8, ky-8, kx+8, ky+8], fill=(217, 119, 6))
    draw.text((kx+15, ky-15), "Knee Joint (K)", fill=(217, 119, 6), font=f_sub)
    draw.text((680, 180), "Femur L2 = 51.9 mm", fill=(217, 119, 6), font=f_sub)
    
    # Foot tip
    tx, ty = 700, 440
    draw.line([kx, ky, tx, ty], fill=(16, 185, 129), width=5)
    draw.ellipse([tx-8, ty-8, tx+8, ty+8], fill=(16, 185, 129))
    draw.text((tx+15, ty+5), "Foot Tip (F)", fill=(16, 185, 129), font=f_sub)
    draw.text((750, 350), "Tibia L3 = 50.0 mm", fill=(16, 185, 129), font=f_sub)
    
    # Distance d
    draw.line([hx, hy, tx, ty], fill=(99, 102, 241), width=2)
    draw.text((620, 320), "d = sqrt(ly^2 + q^2)", fill=(99, 102, 241), font=f_sub)
    
    # Angle labels
    draw.text((540, 500), "beta = pi/2 - asin(ly/d) - acos((d^2 + L2^2 - L3^2)/(2*d*L2))", fill=(185, 28, 28), font=f_p)
    draw.text((540, 535), "gamma = acos((L2^2 + L3^2 - d^2)/(2*L2*L3))", fill=(185, 28, 28), font=f_p)
    draw.text((540, 580), "Reachability Constraint: |L2 - L3| <= d <= (L2 + L3)", fill=(71, 85, 105), font=f_sub)
    
    img.save('images/fig3_kinematics_coordinate_frames.png')
    print("fig3_kinematics_coordinate_frames.png created")

# 5. Gait Timing Diagram
def create_gait_timing():
    w, h = 1000, 550
    img = Image.new('RGB', (w, h), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    f_title, _ = get_fonts(22)
    f_h1, f_p = get_fonts(15)
    f_sub, _ = get_fonts(12)
    
    draw.text((280, 20), "TWO-PHASE DIAGONAL TROT GAIT TIMING DIAGRAM", fill=(15, 23, 42), font=f_title)
    
    legs = ["Left Front (LF)", "Right Hind (RH)", "Right Front (RF)", "Left Hind (LH)"]
    y_starts = [120, 180, 260, 320]
    
    # Time axis
    draw.line([250, 420, 850, 420], fill=(15, 23, 42), width=3)
    draw.text((520, 440), "Time (t) [Total Gait Period = 400 ms]", fill=(15, 23, 42), font=f_h1)
    
    # Tick marks
    draw.text((240, 425), "0 ms", fill=(71, 85, 105), font=f_sub)
    draw.text((390, 425), "100 ms", fill=(71, 85, 105), font=f_sub)
    draw.text((540, 425), "200 ms", fill=(71, 85, 105), font=f_sub)
    draw.text((690, 425), "300 ms", fill=(71, 85, 105), font=f_sub)
    draw.text((830, 425), "400 ms", fill=(71, 85, 105), font=f_sub)
    
    # Phase dividers
    draw.line([250, 80, 250, 420], fill=(226, 232, 240), width=2)
    draw.line([550, 80, 550, 420], fill=(203, 213, 225), width=2)
    draw.line([850, 80, 850, 420], fill=(226, 232, 240), width=2)
    
    draw.text((360, 80), "--- PHASE 1 (0 to 200 ms) ---", fill=(79, 70, 229), font=f_h1)
    draw.text((660, 80), "--- PHASE 2 (200 to 400 ms) ---", fill=(79, 70, 229), font=f_h1)
    
    # Diagonal Pair 1 (LF & RH)
    for i, idx in enumerate([0, 1]):
        draw.text((50, y_starts[idx]+5), legs[idx], fill=(30, 41, 59), font=f_p)
        # Phase 1: Swing (0 - 100ms) + Stance (100 - 200ms)
        draw.rectangle([250, y_starts[idx], 400, y_starts[idx]+35], fill=(254, 202, 202), outline=(220, 38, 38), width=2)
        draw.text((275, y_starts[idx]+8), "SWING (30mm Lift)", fill=(185, 28, 28), font=f_sub)
        
        draw.rectangle([400, y_starts[idx], 550, y_starts[idx]+35], fill=(220, 252, 231), outline=(22, 163, 74), width=2)
        draw.text((435, y_starts[idx]+8), "STANCE", fill=(21, 128, 61), font=f_sub)
        
        # Phase 2: Stance (200 - 400ms)
        draw.rectangle([550, y_starts[idx], 850, y_starts[idx]+35], fill=(220, 252, 231), outline=(22, 163, 74), width=2)
        draw.text((665, y_starts[idx]+8), "STANCE (Ground Propulsion)", fill=(21, 128, 61), font=f_sub)
        
    # Diagonal Pair 2 (RF & LH)
    for i, idx in enumerate([2, 3]):
        draw.text((50, y_starts[idx]+5), legs[idx], fill=(30, 41, 59), font=f_p)
        # Phase 1: Stance (0 - 200ms)
        draw.rectangle([250, y_starts[idx], 550, y_starts[idx]+35], fill=(220, 252, 231), outline=(22, 163, 74), width=2)
        draw.text((365, y_starts[idx]+8), "STANCE (Ground Propulsion)", fill=(21, 128, 61), font=f_sub)
        
        # Phase 2: Swing (200 - 300ms) + Stance (300 - 400ms)
        draw.rectangle([550, y_starts[idx], 700, y_starts[idx]+35], fill=(254, 202, 202), outline=(220, 38, 38), width=2)
        draw.text((575, y_starts[idx]+8), "SWING (30mm Lift)", fill=(185, 28, 28), font=f_sub)
        
        draw.rectangle([700, y_starts[idx], 850, y_starts[idx]+35], fill=(220, 252, 231), outline=(22, 163, 74), width=2)
        draw.text((735, y_starts[idx]+8), "STANCE", fill=(21, 128, 61), font=f_sub)
        
    img.save('images/fig4_gait_timing_state_machine.png')
    print("fig4_gait_timing_state_machine.png created")

# 6. FreeRTOS Dual Core Architecture
def create_freertos_pipeline():
    w, h = 1000, 600
    img = Image.new('RGB', (w, h), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    f_title, _ = get_fonts(22)
    f_h1, f_p = get_fonts(15)
    f_sub, _ = get_fonts(12)
    
    draw.text((230, 20), "FREERTOS DUAL-CORE TASK SCHEDULING AND MUTEX ARBITRATION", fill=(15, 23, 42), font=f_title)
    
    # Core 0 Block
    draw.rounded_rectangle([60, 90, 480, 540], radius=10, fill=(238, 242, 255), outline=(79, 70, 229), width=3)
    draw.text((100, 110), "ESP32 Core 0: Services Task (100 ms)", fill=(67, 56, 202), font=f_h1)
    
    c0_items = [
        "1. FreeRTOS Task: Priority 1, 100KB Stack",
        "2. Asynchronous Web Server (HTTP on Port 80)",
        "3. WebSocket Event Dispatcher (/ws endpoint)",
        "4. Binary Packet Processing (pMove & pTelemetry)",
        "5. Serial Command Line Interface (CLI)",
        "6. Settings Load/Save (Emulated EEPROM)",
        "7. Status Telemetry Formatter (P_TELEMETRY)",
        "8. OLED Framebuffer Refresh (SSD1306 Display)",
        "   -> Acquires i2c_mutex during OLED transfer"
    ]
    for i, it in enumerate(c0_items):
        draw.text((80, 150 + i * 40), it, fill=(30, 41, 59), font=f_p)
        
    # Core 1 Block
    draw.rounded_rectangle([520, 90, 940, 540], radius=10, fill=(240, 253, 244), outline=(22, 163, 74), width=3)
    draw.text((550, 110), "ESP32 Core 1: Locomotion Loop (40 ms)", fill=(21, 128, 61), font=f_h1)
    
    c1_items = [
        "1. Deterministic Loop: Interval = 40,000 us (25 Hz)",
        "2. Failsafe Heartbeat Monitor (FS_WS_count)",
        "3. Diagonal Trot Gait Engine State Advance",
        "4. Linear Body Stance & Parabolic Swing Interpolation",
        "5. 12-DOF Inverse Kinematics Closed-Form Solution",
        "6. Servo Angle Calibration (Offset, Invert, Ratio)",
        "7. I2C Mutex Lock (xSemaphoreTake(i2c_mutex))",
        "8. PCA9685 Hardware Register Updates (12 PWMs)",
        "9. Mutex Release & Execution Time Telemetry"
    ]
    for i, it in enumerate(c1_items):
        draw.text((540, 150 + i * 40), it, fill=(30, 41, 59), font=f_p)
        
    # Central Mutex Block
    draw.rectangle([430, 360, 570, 420], fill=(254, 240, 138), outline=(202, 138, 4), width=2)
    draw.text((440, 375), "I2C MUTEX", fill=(161, 98, 7), font=f_h1)
    draw.text((435, 395), "Binary Semaphore", fill=(161, 98, 7), font=f_sub)
    
    # Arrows to mutex
    draw.line([380, 390, 430, 390], fill=(202, 138, 4), width=3)
    draw.line([570, 390, 620, 390], fill=(202, 138, 4), width=3)
    
    img.save('images/fig5_freertos_dual_core_pipeline.png')
    print("fig5_freertos_dual_core_pipeline.png created")

# 7. WebSocket Packet Structure
def create_websocket_packet():
    w, h = 1000, 480
    img = Image.new('RGB', (w, h), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    f_title, _ = get_fonts(22)
    f_h1, f_p = get_fonts(15)
    f_sub, _ = get_fonts(12)
    
    draw.text((260, 20), "BINARY WEBSOCKET PACKET DATA STRUCTURES", fill=(15, 23, 42), font=f_title)
    
    # Packet 1: Movement Command (Client to ESP32)
    draw.text((60, 70), "(A) Motion Command Packet (Identifier 'M', Length: 14 Bytes, Rate: 20 Hz)", fill=(30, 41, 59), font=f_h1)
    
    m_fields = [
        ("0", "'M'", 40, (254, 226, 226)),
        ("1", "Status", 50, (254, 243, 199)),
        ("2-3", "Move X", 65, (220, 252, 231)),
        ("4-5", "Move Y", 65, (220, 252, 231)),
        ("6-7", "Move Z", 65, (220, 252, 231)),
        ("8-9", "Rot Pitch", 75, (238, 242, 255)),
        ("10-11", "Rot Roll", 75, (238, 242, 255)),
        ("12-13", "Rot Yaw", 75, (238, 242, 255))
    ]
    cur_x = 60
    y = 105
    for offset, name, width, color in m_fields:
        draw.rectangle([cur_x, y, cur_x + width + 40, y + 50], fill=color, outline=(71, 85, 105), width=2)
        draw.text((cur_x + 10, y + 8), name, fill=(15, 23, 42), font=f_p)
        draw.text((cur_x + 10, y + 30), f"Byte {offset}", fill=(100, 116, 139), font=f_sub)
        cur_x += width + 45
        
    draw.text((60, 170), "Equation: VectorComponent = (int16_t(ByteH << 8 | ByteL) / 10000.0) - 1.0  [-1.0 to +1.0]", fill=(71, 85, 105), font=f_sub)
    
    # Packet 2: Telemetry Feedback (ESP32 to Client)
    draw.text((60, 230), "(B) Telemetry Feedback Packet (Identifier 'T', Length: 10 Bytes, Rate: 1 Hz)", fill=(30, 41, 59), font=f_h1)
    
    t_fields = [
        ("0", "'T'", 40, (254, 226, 226)),
        ("1", "Flags", 50, (254, 243, 199)),
        ("2-3", "Status Bits", 85, (254, 243, 199)),
        ("4-5", "Voltage (x1000)", 105, (220, 252, 231)),
        ("6-7", "Current (x1000)", 105, (220, 252, 231)),
        ("8-9", "Loop Time (us)", 105, (238, 242, 255))
    ]
    cur_x = 60
    y = 265
    for offset, name, width, color in t_fields:
        draw.rectangle([cur_x, y, cur_x + width + 40, y + 50], fill=color, outline=(71, 85, 105), width=2)
        draw.text((cur_x + 10, y + 8), name, fill=(15, 23, 42), font=f_p)
        draw.text((cur_x + 10, y + 30), f"Byte {offset}", fill=(100, 116, 139), font=f_sub)
        cur_x += width + 45
        
    draw.text((60, 330), "Telemetry Decoding in JavaScript: DataView(event.data) -> getInt16(offset, false)", fill=(71, 85, 105), font=f_sub)
    draw.text((60, 355), "Eliminates JSON serialization overhead: 14 bytes vs ~180 bytes JSON string per update cycle.", fill=(21, 128, 61), font=f_h1)
    
    img.save('images/fig6_websocket_packet_structure.png')
    print("fig6_websocket_packet_structure.png created")

if __name__ == '__main__':
    create_ymca_logo()
    create_system_arch()
    create_electrical_schematic()
    create_kinematics_diagram()
    create_gait_timing()
    create_freertos_pipeline()
    create_websocket_packet()
    print("All diagrams generated successfully!")
