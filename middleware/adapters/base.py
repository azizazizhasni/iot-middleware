# Classe mère abstraite pour tous les adapters
from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Dict, Any

@dataclass
class NetworkMetrics:
    """Métriques d'un réseau"""
    latency: float          # en ms
    power_consumption: float  # en mA
    bandwidth: float        # en kbps
    range: float           # en mètres
    reliability: float     # 0.0 à 1.0
    energy_cost: float = 0.0
class BaseAdapter(ABC):
    """Interface commune pour tous les adapters réseau"""
    
    def __init__(self, name: str):
        self.name = name
        self.connected = False
        self.metrics = self._get_default_metrics()
        
    @abstractmethod
    def _get_default_metrics(sealf) -> NetworkMetrics:
        """Retourne les métriques par défaut du réseau"""
        pass
    
    @abstractmethod
    def connect(self) -> bool:
        """Établit la connexion au réseau"""
        pass
    
    @abstractmethod
    def disconnect(self) -> bool:
        """Ferme la connexion"""
        pass
    
    @abstractmethod
    def send(self, data: bytes) -> Dict[str, Any]:
        """
        Envoie des données via ce réseau
        
        Returns:
            Dict avec:
                - success: bool
                - latency: float
                - energy_used: float
                - message: str
        """
        pass
    
    def is_available(self) -> bool:
        """Vérifie si le réseau est disponible"""
        return self.connected
    
    def get_metrics(self) -> NetworkMetrics:
        """Retourne les métriques actuelles"""
        return self.metrics