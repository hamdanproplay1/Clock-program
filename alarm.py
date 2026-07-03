import winsound
import datetime


class Alarm:
    
    def beep(self):
        winsound.Beep(1000, 1000)

    def snooze(self,alarm_set):
        time = alarm_set.split(":")
        minute = int(time[1]) + 1
        hour = (time[0])
        alarm_set = f"{hour}:{minute:02}"
        return alarm_set
