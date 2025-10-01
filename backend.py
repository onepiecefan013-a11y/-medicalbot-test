from flask import Flask, jsonify
import time
import threading
from email_alerts import email_alerts  # import email alert instance

app = Flask(__name__)

# Predefined critical patient data
patient_data = {
    "blood_pressure": {"systolic": 195, "diastolic": 140},
    "heart_rate": 160,
    "oxygen_saturation": 92,
    "temperature": 49.5,
    "patient_name": "dev",
    "last_update": None
}

def check_vitals_alerts(patient):
    alerts = []
    bp = patient["blood_pressure"]
    hr = patient["heart_rate"]
    spo2 = patient["oxygen_saturation"]
    temp = patient["temperature"]

    if spo2 < 90:
        alerts.append(f"Extremely Low Oxygen Saturation: {spo2}%")
    if bp["systolic"] > 180 or bp["diastolic"] > 120:
        alerts.append(f"Hypertensive Crisis: {bp['systolic']}/{bp['diastolic']}")
    if hr > 140 or hr < 40:
        alerts.append(f"Dangerous Heart Rate: {hr} BPM")
    if temp > 40:
        alerts.append(f"Hyperthermia: {temp}°C")
    return alerts

def monitor_patient(interval=15):
    while True:
        patient_data["last_update"] = time.time()
        alerts = check_vitals_alerts(patient_data)
        if alerts:
            reason = " | ".join(alerts)
            print(f"🚨 Sending Email alert: {reason}")
            email_alerts.send_alert(reason, patient_data)
        else:
            print("✅ All vitals normal.")
        time.sleep(interval)

@app.route("/status")
def status():
    alerts = check_vitals_alerts(patient_data)
    return jsonify({
        "patient_data": patient_data,
        "alerts": alerts
    })

@app.route("/")
def home():
    return "Patient Monitoring Backend Running - Auto Email Alerts Enabled"

if __name__ == "__main__":
    print("🚀 Starting automatic patient monitoring with email alerts...")
    monitor_thread = threading.Thread(target=monitor_patient, args=(15,))
    monitor_thread.daemon = True
    monitor_thread.start()
    app.run()

