# Pomodoro Time

import time

print("⏳ Welcome to the Pomodoro Timer!")

#نطلب من المستخدم الوقت بالدقايق
mins = int(input("Enter the number of minutes: "))
#الوقت بالثواني
secs = mins * 60

while secs > 0:
    #طباعة الوقت المتبقي
    print(f"🕔Time remaining: {secs // 60}:{secs % 60}", end="\r")
    time.sleep(1)
    secs -= 1