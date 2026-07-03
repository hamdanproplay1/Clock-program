import time
import datetime
from alarm import Alarm


class Clock:
    def __init__(self):
        self.alarm = Alarm()

    def time(self):  
        while True:
            current_time = datetime.datetime.now().strftime("%H:%M %p")          
            print(f"current time: {current_time}")
            break
                
            

    def set_alarm(self):
        alarm_set = input("Set Alarm(H:M): ")
        am_pm = input("Enter pm/am: ").upper()
        together = f"{alarm_set} {am_pm}"
        title = input("Enter a title: ")
       
        while True:
            current_time = datetime.datetime.now().strftime("%H:%M %p")
            print("current time: "+current_time, end='\r', flush=True)
            time.sleep(1)
            if current_time == together:
                self.alarm.beep()

                while True:
                    option = int(input("Close or Snooze(1,2)? "))
                    if option == 2:
                        alarm_set = self.alarm.snooze(alarm_set)
                        together = f"{alarm_set} {am_pm}"
                        print("together "+together)
                        print("current time "+current_time)
                        while True:
                            current_time = datetime.datetime.now().strftime("%H:%M %p")
                            print(current_time, end='\r', flush=True)
                            if current_time == together:
                                self.alarm.beep()
                                break
                    else:
                        print("Closing the alarm")
                        exit()
                
            
            
            