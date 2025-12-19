import time
import random
from typing import Dict, Any
from .base import BaseAdapter, NetworkMetrics

class LoRaAdapter(BaseAdapter):
    """Adapter pour le réseau LoRa"""
    
    def __init__(self, frequency: float = 868.0):
        super().__init__("LoRa")
        self.frequency = frequency  # MHz
        self.connected = True
    
    def _get_default_metrics(self) -> NetworkMetrics:
        return NetworkMetrics(
            latency=2000.0,        # 2 secondes (lent!)
            power_consumption=10.0,   # 10mA (très économique)
            bandwidth=0.3,         # 0.3 kbps (très lent)
            range=5000.0,         # 5 km (longue portée)
            reliability=0.95      # 95% fiable
        )
    
    def connect(self) -> bool:
        print(f"[LoRa] Initialisation à {self.frequency}MHz...")
        time.sleep(1.0)
        self.connected = True
        print("[LoRa] ✅ Prêt")
        return True
    
    def disconnect(self) -> bool:  # ⚠️ IMPORTANT : CETTE MÉTHODE ÉTAIT MANQUANTE !
        print("[LoRa] Déconnexion...")
        self.connected = False
        return True
    
    def send(self, data: bytes) -> Dict[str, Any]:
        if not self.connected:
            return {
                "success": False,
                "latency": 0.0,
                "energy_used": 0.0,
                "message": "Non connecté"
            }
        
        # LoRa est TRÈS lent
        base_latency = self.metrics.latency
        actual_latency = base_latency + random.uniform(-500, 500)
        
        # Mais TRÈS économique
        energy_used = (self.metrics.power_consumption * actual_latency) / 1000
        
        # LoRa a une bonne fiabilité
        success = random.random() > 0.05  # 5% de perte
        
        # Simulation longue attente (LoRa est lent!)
        print(f"[LoRa] 🐌 Transmission en cours (c'est long)...")
        time.sleep(min(actual_latency / 1000, 0.1))  # Simulation réduite
        
        print(f"[LoRa] ✅ {len(data)} bytes transmis")
        print(f"       ⏱️  Latence: {actual_latency/1000:.1f}s")
        print(f"       🔋 Consommation: {energy_used:.2f} mAs")
        print(f"       📡 Portée: {self.metrics.range}m")
        
        return {
            "success": success,
            "latency": actual_latency,
            "energy_used": energy_used,
            "message": "Message envoyé via LoRa"
        }