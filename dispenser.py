import RPi.GPIO as GPIO
import time

TRIG = 23
ECHO = 24
SERVO = 18

GPIO.setmode(GPIO.BCM)
GPIO.setup(TRIG, GPIO.OUT)
GPIO.setup(ECHO, GPIO.IN)
GPIO.setup(SERVO, GPIO.OUT)

pwm = GPIO.PWM(SERVO, 50)
pwm.start(0)

def get_distance():
    GPIO.output(TRIG, False)
    time.sleep(0.05)

    GPIO.output(TRIG, True)
    time.sleep(0.00001)
    GPIO.output(TRIG, False)

    while GPIO.input(ECHO) == 0:
        pulse_start = time.time()
    while GPIO.input(ECHO) == 1:
        pulse_end = time.time()

    duration = pulse_end - pulse_start
    return round(duration * 17150, 2)

def dispense():
    pwm.ChangeDutyCycle(7)   # press
    time.sleep(0.6)
    pwm.ChangeDutyCycle(2)   # release
    time.sleep(0.4)
    pwm.ChangeDutyCycle(0)

try:
    while True:
        dist = get_distance()
        print(f"{dist} cm")

        if dist < 8:
            dispense()
            time.sleep(3)  # cooldown

        time.sleep(0.2)

except KeyboardInterrupt:
    pass

finally:
    pwm.stop()
    GPIO.cleanup()
