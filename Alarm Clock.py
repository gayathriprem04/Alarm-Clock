import time
import os
import platform

class AlarmClock:
    def __init__(self):
        self.alarms = []
        self.snooze_time = 5

    def add_alarm(self, alarm_time):
        """Add a new alarm to the list."""
        self.alarms.append({"time": alarm_time})
        print(f"Alarm set for {alarm_time}.")

    def set_snooze_time(self, minutes):
        """Set custom snooze time."""
        self.snooze_time = minutes
        print(f"Snooze time set to {minutes} minutes.")

    def play_alarm(self):
        """Play a basic system sound or message."""
        print("Time's up! Alarm ringing...")

        if platform.system() == "Windows":
            import winsound
            winsound.Beep(1000, 1000)
        else:
            os.system('echo -e "\a"')

    def snooze_alarm(self):
        """Snooze the alarm for the specified snooze time."""
        print(f"Snoozing alarm for {self.snooze_time} minutes...")
        time.sleep(self.snooze_time * 60)
        self.check_alarms()

    def check_alarms(self):
        """Check if any alarms need to ring."""
        while True:
            current_time = time.strftime("%H:%M")
            for alarm in self.alarms:
                if current_time == alarm["time"]:
                    self.play_alarm()
                    self.alarms.remove(alarm)
                    self.snooze_alarm()
            time.sleep(30)

    def start(self):
        """Start the alarm clock."""
        print("Alarm Clock is running...")
        self.check_alarms()


if __name__ == "__main__":
    alarm_clock = AlarmClock()

    while True:
        alarm_time = input("Enter alarm time in HH:MM format (24-hour) or type 'done' to finish: ")

        if alarm_time.lower() == 'done':
            break

        if len(alarm_time) == 5 and alarm_time[2] == ':' and alarm_time[:2].isdigit() and alarm_time[3:].isdigit():
            alarm_clock.add_alarm(alarm_time)
        else:
            print("Invalid time format. Please enter in HH:MM format.")

    snooze_minutes = input("Enter snooze time in minutes (default is 5 minutes): ")
    if snooze_minutes.isdigit():
        alarm_clock.set_snooze_time(int(snooze_minutes))
    else:
        print("Invalid snooze time. Using default 5 minutes.")

    alarm_clock.start()
