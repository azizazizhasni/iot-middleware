from dataclasses import dataclass
from typing import Dict, List, Optional
from enum import Enum
from .adapters.base import NetworkMetrics

class MessagePriority(Enum):
    """Priorité des messages"""
    LOW = "low"        # Données périodiques normales
    MEDIUM = "medium"  # Alertes modérées
    HIGH = "high"      # Urgences critiques

@dataclass
class MessageContext:
    """Contexte d'un message pour décision"""
    data_size: int          # Taille en bytes
    priority: MessagePriority
    battery_level: float    # 0.0 à 100.0
    location: str          # "indoor", "outdoor", "remote"
    retry_count: int = 0   # Nombre de tentatives

class NetworkPolicy:
    """Algorithme intelligent de choix de réseau"""
    
    def __init__(self):
        self.decision_history = []
        
    def choose_network(self, 
                      available_networks: List[str],
                      context: MessageContext,
                      networks_metrics: Dict[str, NetworkMetrics]) -> Optional[str]:
        """
        Choisit le meilleur réseau selon le contexte
        
        Args:
            available_networks: Liste des réseaux disponibles
            context: Contexte du message
            networks_metrics: Métriques de chaque réseau
            
        Returns:
            Nom du réseau choisi ou None si aucun adapté
        """
        
        # Si aucun réseau disponible
        if not available_networks:
            return None
        
        # FILTRE 1: Éliminer les réseaux incapables
        suitable_networks = self._filter_capable_networks(
            available_networks, context, networks_metrics
        )
        
        if not suitable_networks:
            return None
        
        # FILTRE 2: Noter chaque réseau
        network_scores = {}
        for network in suitable_networks:
            score = self._calculate_score(network, context, networks_metrics[network])
            network_scores[network] = score
        
        # FILTRE 3: Choisir le meilleur
        chosen = max(network_scores.items(), key=lambda x: x[1])[0]
        
        # Enregistrer la décision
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
            
            # Règle 1: Taille message vs bande passante
            if context.data_size > metric.bandwidth * 10:  # 10 secondes max
                continue
            
            # Règle 2: Urgence vs latence
            if context.priority == MessagePriority.HIGH and metric.latency > 1000:
                continue
                
            # Règle 3: Localisation vs portée
            if context.location == "remote" and metric.range < 1000:
                continue
                
            capable.append(network)
        
        return capable
    
    def _calculate_score(self, network, context, metric):
        """Calcule un score pour un réseau (0-100)"""
        score = 0.0
        
        # 1. SCORE PRIORITÉ (40%)
        if context.priority == MessagePriority.HIGH:
            # Haute priorité: privilégier vitesse
            latency_score = max(0, 100 - (metric.latency / 10))
            score += latency_score * 0.4
        else:
            # Basse/moyenne priorité: privilégier économie
            power_score = max(0, 100 - metric.power_consumption)
            score += power_score * 0.4
        
        # 2. SCORE FIABILITÉ (30%)
        reliability_score = metric.reliability * 100
        score += reliability_score * 0.3
        
        # 3. SCORE BATTERIE (20%)
        if context.battery_level < 30:
            # Batterie faible: privilégier économie
            power_score = max(0, 100 - metric.power_consumption)
            score += power_score * 0.2
        else:
            # Batterie OK: équilibre
            balance_score = 50  # Score neutre
            score += balance_score * 0.2
        
        # 4. SCORE RÉESSAI (10%)
        if context.retry_count > 0:
            # Après échec: privilégier fiabilité
            score += metric.reliability * 100 * 0.1
        else:
            score += 50 * 0.1  # Score neutre
        
        return round(score, 2)
    
    def _get_timestamp(self):
        from datetime import datetime
        return datetime.now().isoformat()
    
    def get_statistics(self):
        """Retourne les statistiques des décisions"""
        if not self.decision_history:
            return {}
        
        stats = {
            "total_decisions": len(self.decision_history),
            "network_choices": {},
            "average_score": 0.0
        }
        
        # Comptage des choix
        for decision in self.decision_history:
            network = decision["chosen"]
            stats["network_choices"][network] = stats["network_choices"].get(network, 0) + 1
        
        return stats