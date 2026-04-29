import time
import datetime
import pygame


def set_alarm(alarm_time):
    while True:
        sound_file = "alarm_Sound.mp3"
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        print("Current time:", current_time)
        if current_time == alarm_time:
            print("Alarm ringing!")
            pygame.mixer.init()
            pygame.mixer.music.load(sound_file)
            pygame.mixer.music.play()
            while pygame.mixer.music.get_busy():
                time.sleep(1)
            break
        time.sleep(1)
    
def main():
    alarm_time = input("Enter the alarm time in millitary time (HH:MM:SS): ")
    set_alarm(alarm_time)




if __name__ == "__main__":
    main()

