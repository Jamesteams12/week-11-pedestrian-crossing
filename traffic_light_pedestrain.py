from gpiozero import LED, Button, Buzzer
from threading import Event
from time import sleep

car_red = LED(17)
car_yellow = LED(27)
car_green = LED(22)
ped_red = LED(5)
ped_green = LED(6)
buzzer = Buzzer(18)
btn = Button(2)

walk_requested = Event()
btn.when_pressed = walk_requested.set

def all_off():
    for x in (car_red, car_yellow, car_green, ped_red, ped_green):
        x.off()
    buzzer.off()

def cars_green():
    # cars green + ped red + wait for button or 30s
    car_green.on()
    car_red.off()
    ped_red.on()
    ped_green.off()

def cars_yellow():
    # cars yellow + ped red + 2s wait
    car_red.off()
    car_green.off()
    car_yellow.on()
    ped_red.on()

def ped_walk():
    # cars red + ped green + buzzer slow beep 5s
    car_red.on()
    car_yellow.off()
    car_green.off()
    ped_red.off()
    ped_green.on()
    buzzer.beep(on_time=1, off_time=1)
    sleep(5)
    buzzer.off()

def ped_flash():
    # ped green flashes + buzzer fast 3s warning
    buzzer.beep(on_time=0.5, off_time=0.5)
    for _ in range (3):
        ped_green.off()
        sleep(0.5)
        ped_green.on()
        sleep(0.5)
    buzzer.off()

try:
    while True:
        cars_green()
        if walk_requested.is_set():
            sleep(3)
            cars_yellow()
            sleep(2)
            ped_walk()
            sleep(1)
            ped_flash()
            walk_requested.clear()
except KeyboardInterrupt:
    all_off()