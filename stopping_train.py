from mindstorms import *
from spikedev.sensor import *
from pylgbst import get_connection_bleak
from pylgbst.hub import SmartHub
import time

# Mindstorms setup
mindstorms_hub = Hub()
mindstorms_hub.port.B.mode(DistanceSensorMode.DISTL)
sleep(3)
ds = DistanceSensor(mindstorms_hub.port.B)



# Train Setup: 90:84:2B:CA:35:BC
conn = get_connection_bleak(hub_mac='90:84:2B:CA:35:BC')
hub = SmartHub(conn)

def go(hub, go_time: int, speed: float):
    s = 0
    while s < speed:
        s += 0.1
        hub.port_A.power(s)
    
    time.sleep(go_time)
    hub.port_A.stop()

train_leaving = False
hub.port_A.power(0.4)

while 





while True:
    d = ds.value()[0]
    
    if d < 10:
        train_in_station = True
    else:
        train_in_station = False
        train_leaving = False
        print("train left station")

    if train_in_station == True and not train_leaving:
        hub.port_A.stop()
        time.sleep(5)
        hub.port_A.power(0.4)
        train_leaving = True
        
        
    
