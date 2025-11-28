import random
import time
import paho.mqtt.client as mqtt
import ssl

BROKER = "b71d95f41ad349f585e945139bb2afe0.s1.eu.hivemq.cloud"
PORT = 8883
TOPIC1 = "voltage"
TOPIC2 = "currunt"

client = mqtt.Client("RandomPublisher")
client.username_pw_set("Test24", "Test24Test24")
client.tls_set(cert_reqs=ssl.CERT_NONE)
client.tls_insecure_set(True)
client.connect(BROKER, PORT)

def generate_voltage():
    """رقم بين 215 و 230"""
    return round(random.uniform(215, 230), 2)  # رقم عشري بدقتين

def generate_current():
    """رقم بين 1 و 3"""
    return round(random.uniform(1, 3), 2)

try:
    while True:
        voltage = generate_voltage()
        current = generate_current()
        
        client.publish(TOPIC1, voltage)
        client.publish(TOPIC2, current)
        
        print(f"Published {voltage}V to {TOPIC1}, {current}A to {TOPIC2}")
        
        time.sleep(1)  # كل ثانية
except KeyboardInterrupt:
    print("Exiting...")
