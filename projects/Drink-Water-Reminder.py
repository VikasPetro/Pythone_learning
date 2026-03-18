import time
from plyer import notification
while True:
    print("Please Sip Some Water")
    notification.notify(title="please drink some water",
                        mesaage="you need to drink some water",)
    time(60*60);