from pylgbst import get_connection_bleak
from pylgbst.hub import SmartHub
import time
from pylgbst.hub import RemoteHandset




# train hub: 90:84:2B:CA:35:BC

conn = get_connection_bleak(hub_mac='90:84:2B:CA:35:BC')


def go(hub, go_time: int, speed: float):
    s = 0
    while s < speed:
        s += 0.1
        hub.port_A.power(s)
    
    time.sleep(go_time)
    hub.port_A.stop()
b  = 0
try:
    hub = SmartHub(conn)
    while True:
        if b == 100:
            b = 0
        else:
            
            hub.port_B.set_brightness(b)
            b = b + 10
            time.sleep(0.55)
        


      
       









       



        #  hub.port_B.set_brightness(100)
        #  time.sleep(20)
        #  # Shutdown the ligth
        #  hub.port_B.set_brightness(0)

finally:
    conn.disconnect()
