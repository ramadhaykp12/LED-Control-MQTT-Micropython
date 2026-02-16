import network
import time
from machine import Pin
from umqtt.simple import MQTTClient  # Memanggil file simple.py yang Anda buat

# Konfigurasi WiFi Wokwi
WIFI_SSID = "ID WIFI ANDA"
WIFI_PASSWORD = "PASSWORD WIFI"

# Konfigurasi MQTT (Gunakan Topic Unik agar tidak bentrok dengan user lain)
MQTT_CLIENT_ID = "pico-wokwi-xyz-123" 
MQTT_BROKER    = "broker.hivemq.com"
MQTT_TOPIC     = "pico/belajar/led"

# Setup LED di Pin GP15
led = Pin(12, Pin.OUT)

def sub_cb(topic, msg):
    print(f"Pesan masuk: {msg}")
    if msg == b'ON':
        led.value(1)
        print("LED ON")
    elif msg == b'OFF':
        led.value(0)
        print("LED OFF")

def connect_wifi():
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    wlan.connect(WIFI_SSID, WIFI_PASSWORD)
    while not wlan.isconnected():
        print(".", end="")
        time.sleep(0.5)
    print("\nWiFi Terhubung!")

def connect_mqtt():
    client = MQTTClient(MQTT_CLIENT_ID, MQTT_BROKER)
    client.set_callback(sub_cb)
    client.connect()
    client.subscribe(MQTT_TOPIC)
    print(f"Subscribed ke topik: {MQTT_TOPIC}")
    return client

# Jalankan Program
connect_wifi()
client = connect_mqtt()

print("Menunggu perintah MQTT...")

try:
    while True:
        client.check_msg() # Mengecek apakah ada pesan masuk
        time.sleep(0.5)
except Exception as e:
    print("Terjadi error, merestart...")
    time.sleep(2)
    import machine
    machine.reset()
