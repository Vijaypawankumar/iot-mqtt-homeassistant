import time
import json
import random
import paho.mqtt.client as mqtt
from datetime import datetime

# ================================
# ✅ STUDENT DETAILS (MANDATORY)
# ================================
STUDENT_NAME = "Yeruva Vijay Pavan Kumar Reddy"
UNIQUE_ID = "42612055"   # Your Register Number

# ✅ UNIQUE MQTT TOPIC (MANDATORY & MUST BE UNIQUE)
TOPIC = "home/vijay-2025/sensor"

# ================================
# ✅ MQTT BROKER CONFIG
# ================================
BROKER = "localhost"
PORT = 1883

DATA_TOPIC = TOPIC
DISCOVERY_PREFIX = "homeassistant"

client = mqtt.Client()
client.connect(BROKER, PORT, 60)

print("Connected to MQTT Broker")

# ================================
# ✅ MQTT AUTO DISCOVERY CONFIG
# ================================
sensors = {
    "temperature": {
        "name": "Student Temperature",
        "unit": "°C",
        "device_class": "temperature",
        "value_template": "{{ value_json.temperature }}"
    },
    "humidity": {
        "name": "Student Humidity",
        "unit": "%",
        "device_class": "humidity",
        "value_template": "{{ value_json.humidity }}"
    },
    "light": {
        "name": "Student Light Level",
        "unit": "lx",
        "value_template": "{{ value_json.light_level }}"
    },
    "name": {
        "name": "Student Name",
        "unit": "",
        "value_template": "{{ value_json.student_name }}"
    },
    "updated": {
        "name": "Last Updated",
        "unit": "",
        "value_template": "{{ value_json.last_updated }}"
    },
    "status": {
        "name": "Student Device Status",
        "unit": "",
        "value_template": "{{ value_json.status }}"
    },
    "daynight": {
        "name": "Day or Night",
        "unit": "",
        "value_template": "{{ value_json.day_night }}"
    }
}

# ✅ SEND AUTO DISCOVERY TO HOME ASSISTANT
for key, sensor in sensors.items():
    discovery_topic = f"{DISCOVERY_PREFIX}/sensor/{UNIQUE_ID}/{key}/config"

    payload = {
        "name": sensor["name"],
        "state_topic": DATA_TOPIC,
        "unit_of_measurement": sensor["unit"],
        "value_template": sensor["value_template"],
        "unique_id": f"{UNIQUE_ID}_{key}",
        "device": {
            "identifiers": [UNIQUE_ID],
            "name": "Student IoT Device",
            "manufacturer": "Nakshatra Automation",
            "model": "Virtual Sensor Node"
        }
    }

    client.publish(discovery_topic, json.dumps(payload), retain=True)
    print("Discovery sent for:", sensor["name"])

# ================================
# ✅ LIVE DATA PUBLISH LOOP
# ================================
while True:
    temperature = round(random.uniform(20.0, 35.0), 2)
    humidity = round(random.uniform(30.0, 80.0), 2)
    light_level = random.randint(100, 900)

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    day_night = "Day" if light_level > 300 else "Night"

    data = {
        "student_name": STUDENT_NAME,
        "unique_id": UNIQUE_ID,
        "temperature": temperature,
        "humidity": humidity,
        "light_level": light_level,
        "last_updated": now,
        "status": "Online",
        "day_night": day_night
    }

    payload = json.dumps(data)
    client.publish(DATA_TOPIC, payload)

    print("Published:", payload)
    time.sleep(5)
