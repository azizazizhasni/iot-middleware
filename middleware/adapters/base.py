from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Dict, Any

@dataclass
class NetworkMetrics:
    latency: float          
    power_consumption: float  
    bandwidth: float        
    range: float           
    reliability: float     
    energy_cost: float = 0.0
class BaseAdapter(ABC):
    
    
    def __init__(self, name: str):
        self.name = name
        self.connected = False
        self.metrics = self._get_default_metrics()
        
    @abstractmethod
    def _get_default_metrics(sealf) -> NetworkMetrics:
        pass
    
    @abstractmethod
    def connect(self) -> bool:
        pass
    
    @abstractmethod
    def disconnect(self) -> bool:
        pass
    
    @abstractmethod
    def send(self, data: bytes) -> Dict[str, Any]:
        
        pass
    
    def is_available(self) -> bool:
        return self.connected
    
    def get_metrics(self) -> NetworkMetrics:
        return self.metrics