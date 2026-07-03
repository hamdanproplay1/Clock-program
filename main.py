from clock import Clock
from alarm import Alarm

clock = Clock()

while True:
    choice = int(input("Do you want to set alarm or check current time(1,2)? "))

    if choice == 1:
        clock.time()
    elif choice == 2:
        clock.set_alarm()
    else:
        break