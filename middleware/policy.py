from dataclasses import dataclass
from typing import Dict, List, Optional
from enum import Enum
from .adapters.base import NetworkMetrics

class MessagePriority(Enum):
    LOW = "low"       
    MEDIUM = "medium" 
    HIGH = "high"      
@dataclass
class MessageContext:
    data_size: int          
    priority: MessagePriority
    battery_level: float
    location: str          
    retry_count: int = 0   

class NetworkPolicy:
    
    def __init__(self):
        self.decision_history = []
        
    def choose_network(self, 
                      available_networks: List[str],
                      context: MessageContext,
                      networks_metrics: Dict[str, NetworkMetrics]) -> Optional[str]:
        
        
        if not available_networks:
            return None
        
        suitable_networks = self._filter_capable_networks(
            available_networks, context, networks_metrics
        )
        
        if not suitable_networks:
            return None
        
        network_scores = {}
        for network in suitable_networks:
            score = self._calculate_score(network, context, networks_metrics[network])
            network_scores[network] = score
        
        chosen = max(network_scores.items(), key=lambda x: x[1])[0]
        
        self.decision_history.append({
            "chosen": chosen,
            "context": context,
            "scores": network_scores,
            "timestamp": self._get_timestamp()
        })
        
        return chosen
    
    def _filter_capable_networks(self, networks, context, metrics):
        """Élimine les réseaux incapables de transmettre le message"""
        capable = []
        
        for network in networks:
            metric = metrics[network]
            
            if context.data_size > metric.bandwidth * 10: 
                continue
            
            if context.priority == MessagePriority.HIGH and metric.latency > 1000:
                continue
                
            if context.location == "remote" and metric.range < 1000:
                continue
                
            capable.append(network)
        
        return capable
    
    def _calculate_score(self, network, context, metric):
        score = 0.0
        
        if context.priority == MessagePriority.HIGH:
            latency_score = max(0, 100 - (metric.latency / 10))
            score += latency_score * 0.4
        else:
            power_score = max(0, 100 - metric.power_consumption)
            score += power_score * 0.4
        
        reliability_score = metric.reliability * 100
        score += reliability_score * 0.3
        
        if context.battery_level < 30:
            power_score = max(0, 100 - metric.power_consumption)
            score += power_score * 0.2
        else:
            balance_score = 50  
            score += balance_score * 0.2
        
        if context.retry_count > 0:
            score += metric.reliability * 100 * 0.1
        else:
            score += 50 * 0.1 
        
        return round(score, 2)
    
    def _get_timestamp(self):
        from datetime import datetime
        return datetime.now().isoformat()
    
    def get_statistics(self):
        if not self.decision_history:
            return {}
        
        stats = {
            "total_decisions": len(self.decision_history),
            "network_choices": {},
            "average_score": 0.0
        }
        
        for decision in self.decision_history:
            network = decision["chosen"]
            stats["network_choices"][network] = stats["network_choices"].get(network, 0) + 1
        
        return stats