import time
import random
import paho.mqtt.client as mqtt
from typing import Dict, Any
from .base import BaseAdapter, NetworkMetrics

class WiFiMQTTAdapter(BaseAdapter):

    def __init__(self):
        super().__init__("WiFi")
        self.connected = False
        self.client = mqtt.Client()

    def _get_default_metrics(self) -> NetworkMetrics:
        return NetworkMetrics(
            latency=random.uniform(20, 80),          
            power_consumption=random.uniform(3, 6),  
            bandwidth=random.uniform(5000, 20000),   
            range=30.0,                              
            reliability=0.95                         
        )

    def disconnect(self) -> bool:
        if self.connected:
            try:
                self.client.loop_stop()
                self.client.disconnect()
            except Exception:
                pass
        self.connected = False
        return True

   
    def connect(self) -> bool:
        print("[WiFi/MQTT] Connexion au broker...")

        try:
            self.client.connect("test.mosquitto.org", 1883, 60)
            self.client.loop_start()
            time.sleep(1)
            self.connected = True
            print("[WiFi/MQTT]  Connecté via MQTT")
            return True

        except Exception:
            print("[WiFi/MQTT]  MQTT indisponible → Mode simulation activé")
            self.connected = True
            return True

    
    def send(self, data: bytes) -> Dict[str, Any]:
        if not self.connected:
            return self._simulate_send(data)

        try:
            result = self.client.publish("iot/middleware", data.decode())

            if result.rc == mqtt.MQTT_ERR_SUCCESS:
                print(f"[WiFi/MQTT]  Message MQTT envoyé: {data[:30]}...")
                return {
                    "success": True,
                    "latency": random.uniform(20, 80),
                    "energy_used": random.uniform(3, 6),
                    "message": "Envoyé via MQTT"
                }
            else:
                return self._simulate_send(data)

        except Exception:
            return self._simulate_send(data)

   
    def _simulate_send(self, data: bytes) -> Dict[str, Any]:
        print(f"[WiFi] 📡 Simulation WiFi: {data[:30]}...")
        return {
            "success": True,
            "latency": random.uniform(30, 60),
            "energy_used": random.uniform(3, 6),
            "message": "Simulation WiFi"
        }
