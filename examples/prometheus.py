
from time import sleep
from prometheus_client import start_http_server, Gauge
from grow.moisture import Moisture

moisture_guage = Gauge('growhat_moisture', 'Soil moisture level', [ "channel" ])

def meter_reader(meter):
    return lambda: float(meter.moisture)

for channel in range(1,4):
    moisture_guage.labels(channel=str(channel)).set_function(meter_reader(Moisture(channel)))

if __name__ == '__main__':
    # Start up the server to expose the metrics.
    start_http_server(8000)
    while(True):
        sleep(1)
