from mindstorms import *
from spikedev.sensor import *
hub = Hub()

sleep(2)
hub.port.B.mode(DistanceSensorMode.DISTL)

sleep(2)
ds = DistanceSensor(hub.port.B)

while True:
    print(ds.value())
    sleep(1)
