# Real-Time IoT Sensor Monitoring Using MQTT and Home Assistant

---

## 👨‍🎓 Student Information

- Full Name: Yeruva Vijay Pavan Kumar Reddy  
- Register Number (Unique ID): 42612055  
- Organization / Course: Nakshatra Automation – IoT & Home Assistant Training  
- Project Title: Real-Time IoT Sensor Monitoring Using MQTT and Home Assistant  
- MQTT Topic Used: home/vijay-2025/sensor  

---

## 📌 Project Overview

This project demonstrates a real-time IoT-based sensor monitoring system using Python, MQTT (Mosquitto Broker), and Home Assistant. The system simulates live sensor values such as temperature, humidity, and light intensity, transmits them using MQTT, and visualizes them on a live dashboard inside Home Assistant. The project is implemented using Docker-based Home Assistant and follows all Nakshatra Automation assignment requirements.

---

## 🎯 Objectives of the Project

- To understand MQTT communication using publish and subscribe method  
- To simulate IoT sensor data using Python  
- To integrate Python with Mosquitto MQTT broker  
- To auto-discover sensors in Home Assistant  
- To display live sensor values in real-time  
- To implement device status, timestamp, and binary sensors  
- To build a complete IoT monitoring pipeline  

---

## ⚙️ Software & Tools Used

Python 3.x – Sensor data simulation  
Paho-MQTT – MQTT communication  
Mosquitto MQTT Broker – Message broker  
Home Assistant – Dashboard visualization  
Docker Desktop – Container platform  
Windows OS – Development environment  

---

## 📡 Sensors Implemented

Student Temperature – Live temperature data  
Student Humidity – Live humidity data  
Student Light Level – Light intensity  
Student Name – Displays student name  
Device Status – Shows Online / Offline  
Last Updated – Timestamp of last update  
Day/Night Sensor – Binary sensor based on light  

---

## 🧠 System Architecture

Python Script → MQTT Broker (Mosquitto) → Home Assistant → Live Dashboard

---

## 📂 Project Files

mqtt_sensor.py – Python MQTT publisher script  
README.md – Project documentation  

---

## 📝 Python Script Functionality (mqtt_sensor.py)

The Python script connects to the MQTT broker, sends Home Assistant auto-discovery configuration, and publishes live sensor data every 5 seconds. It publishes temperature, humidity, light level, student name, unique ID, device status, last updated timestamp, and day/night status automatically.

---

## 🚀 Steps to Run the Project

Step 1 – Start Docker Containers  
Open Command Prompt and run:  
docker start mosquitto  
docker start homeassistant  
docker ps  

Step 2 – Run the Python MQTT Publisher  
cd C:\Users\pavan\Desktop  
python mqtt_sensor.py  

If successful, the terminal will continuously display published data confirming that the system is live.

Step 3 – Open Home Assistant Dashboard  
Open browser and go to:  
http://localhost:8123  

You will see live temperature, humidity, light intensity, student name, device status, last updated time, and day/night status.

---

## ✅ Output Verification

Sensor values update every 5 seconds  
MQTT communication works successfully  
Home Assistant dashboard reflects real-time values  
Device shows Online while Python script is running  
Day/Night status changes automatically based on light value  

---

## 📊 Project Results

Successful real-time sensor simulation  
Stable MQTT data transmission  
Auto-discovered sensors in Home Assistant  
Live dashboard visualization  
Docker-based deployment  
Fully compliant with Nakshatra Automation project guidelines  

---

## 🏁 Conclusion

This project successfully demonstrates a complete real-time IoT monitoring system using Python, MQTT, and Home Assistant. It integrates sensor simulation, message communication, and dashboard visualization into a single working pipeline suitable for real-world IoT applications.

---

## 🔮 Future Enhancements

Integration with real IoT hardware sensors  
Mobile application monitoring  
Cloud-based MQTT broker  
Data storage and analytics  
Alert and notification system  

---

## 📌 Author Details

Name: Yeruva Vijay Pavan Kumar Reddy  
Register Number: 42612055  
Organization: Nakshatra Automation  
Project Type: Real-Time IoT Monitoring  

---

This repository is created strictly for academic and training purposes.
