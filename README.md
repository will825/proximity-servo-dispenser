# Proximity Servo Dispenser (Raspberry Pi)

A Raspberry Pi hardware project that uses an ultrasonic distance sensor to detect when something is close,
then triggers a servo to perform a press/release "dispense" action.

## How it works
- Reads distance continuously from an ultrasonic sensor
- If distance is below a threshold (default: **8 cm**), it runs a servo "press" then "release"
- Includes a cooldown to prevent repeated triggering

## Wiring
See [`docs/wiring.md`](docs/wiring.md).

## Run
```bash
python3 dispenser.py
