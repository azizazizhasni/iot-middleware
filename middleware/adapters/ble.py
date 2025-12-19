import time
import random
from typing import Dict, Any
from .base import BaseAdapter, NetworkMetrics

class BLEAdapter(BaseAdapter):
    """Adapter pour Bluetooth Low Energy"""
    
    def __init__(self, device_name: str = "IoT_Device"):
        super().__init__("BLE")
        self.device_name = device_name
        self.paired = False
    
    def _get_default_metrics(self) -> NetworkMetrics:
        return NetworkMetrics(
            latency=100.0,         # 100ms
            power_consumption=20.0,   # 20mA
            bandwidth=1000.0,      # 1 Mbps
            range=10.0,           # 10 mètres (courte portée)
            reliability=0.90      # 90% fiable
        )
    
    def pair(self) -> bool:
        """Appairage BLE (spécifique à BLE)"""
        print(f"[BLE] Appairage avec {self.device_name}...")
        time.sleep(0.3)
        self.paired = True
        self.connected = True
        print("[BLE] ✅ Appairé et connecté")
        return True
    
    def connect(self) -> bool:
        # Pour BLE, on doit d'abord s'appairer
        return self.pair()
    
    def disconnect(self) -> bool:  # ⚠️ AJOUTE CETTE MÉTHODE !
        """Déconnecte BLE"""
        print("[BLE] Déconnexion...")
        self.connected = False
        self.paired = False
        return True
    
    def send(self, data: bytes) -> Dict[str, Any]:
        if not self.connected:
            return {
                "success": False,
                "latency": 0.0,
                "energy_used": 0.0,
                "message": "Non appairé"
            }
        
        # BLE : bon compromis vitesse/consommation
        base_latency = self.metrics.latency
        actual_latency = base_latency + random.uniform(-20, 20)
        energy_used = (self.metrics.power_consumption * actual_latency) / 1000
        
        # Fiabilité moyenne
        success = random.random() > 0.08  # 8% de perte
        
        time.sleep(actual_latency / 1000)
        
        print(f"[BLE] 📱 Envoi de {len(data)} bytes")
        print(f"       Latence: {actual_latency:.1f}ms")
        print(f"       Consommation: {energy_used:.2f} mAs")
        print(f"       Portée: {self.metrics.range}m (courte)")
        
        return {
            "success": success,
            "latency": actual_latency,
            "energy_used": energy_used,
            "message": "Message envoyé via BLE"
        }