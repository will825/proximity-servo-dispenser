# Wiring Reference (BCM)

GPIO numbering uses **BCM mode**.

## Components
- Raspberry Pi
- Ultrasonic distance sensor (e.g., HC-SR04)
- Servo motor (used to press/release a mechanism)

## GPIO Pins (BCM)
| Part | Signal | GPIO |
|------|--------|-----|
| Ultrasonic | TRIG | GPIO 23 |
| Ultrasonic | ECHO | GPIO 24 *(level shift required)* |
| Servo | PWM signal | GPIO 18 |

## Power + Ground
- All components must share a common **GND** with the Raspberry Pi.
- Servo should ideally be powered from an external 5V supply (with shared ground) if it draws significant current.

## Important: ECHO Level Shifting
Many ultrasonic sensors output **5V** on ECHO. The Raspberry Pi GPIO pins are **3.3V max**.
Use a voltage divider (or level shifter) between sensor ECHO and GPIO 24.
