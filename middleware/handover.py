import time
from typing import Dict, Any
from enum import Enum

class HandoverState(Enum):
    IDLE = "idle"
    PREPARING = "preparing"
    EXECUTING = "executing"
    COMPLETED = "completed"
    FAILED = "failed"

class HandoverManager:
    """Gère les transitions entre réseaux (handover)"""
    
    def __init__(self):
        self.state = HandoverState.IDLE
        self.handover_history = []
        
    def execute(self, 
                from_network: str, 
                to_network: str,
                adapters: Dict[str, Any]) -> Dict[str, Any]:
        """
        Exécute un handover entre deux réseaux
        
        Args:
            from_network: Réseau actuel
            to_network: Nouveau réseau
            adapters: Dictionnaire des adapters
            
        Returns:
            Résultat du handover
        """
        
        print(f"\n DÉBUT HANDOVER: {from_network} → {to_network}")
        
        if from_network == to_network:
            return {"success": True, "message": "Même réseau, pas de changement"}
        
        if to_network not in adapters:
            return {"success": False, "message": f"Réseau {to_network} inconnu"}
        
        self.state = HandoverState.PREPARING
        print("   Phase 1: Préparation...")
        
        target_adapter = adapters[to_network]
        if not target_adapter.is_available():
            print(f"     {to_network} non disponible, tentative connexion...")
            if not target_adapter.connect():
                self.state = HandoverState.FAILED
                return {"success": False, "message": f"Impossible de connecter {to_network}"}
        
        self.state = HandoverState.EXECUTING
        print("   Phase 2: Exécution...")
        
        start_time = time.time()
        
        steps = [
            "Sauvegarde état connexion actuelle",
            "Préparation nouvelle connexion",
            "Transfert sessions actives",
            "Basculer trafic"
        ]
        
        for i, step in enumerate(steps, 1):
            print(f"   [{i}/4] {step}")
            time.sleep(0.2) 
        
        self.state = HandoverState.COMPLETED
        print("   Phase 3: Finalisation...")
        
        old_adapter = adapters.get(from_network)
        if old_adapter and old_adapter != target_adapter:
            if from_network == "WiFi": 
                old_adapter.disconnect()
        
        handover_time = (time.time() - start_time) * 1000  
        
        self.state = HandoverState.COMPLETED
        print(f"    Handover terminé en {handover_time:.1f}ms")
        
        self.handover_history.append({
            "from": from_network,
            "to": to_network,
            "time_ms": handover_time,
            "timestamp": time.time(),
            "success": True
        })
        
        return {
            "success": True,
            "handover_time_ms": handover_time,
            "message": f"Handover réussi: {from_network} → {to_network}"
        }
    
    def emergency_handover(self, failed_network: str, adapters: Dict[str, Any]) -> str:
        """
        Handover d'urgence suite à une panne
        
        Args:
            failed_network: Réseau en panne
            adapters: Tous les adapters
            
        Returns:
            Nouveau réseau choisi
        """
        print(f" HANDOVER D'URGENCE: Panne {failed_network}")
        
        available = [name for name, adapter in adapters.items() 
                    if name != failed_network and adapter.is_available()]
        
        if not available:
            print("    AUCUN réseau de secours disponible!")
            return None
        
        chosen = available[0]  
        
        result = self.execute(failed_network, chosen, adapters)
        
        if result["success"]:
            print(f"    Secours activé sur {chosen}")
            return chosen
        else:
            print(f"    Échec handover d'urgence")
            return None
    
    def get_statistics(self):
        if not self.handover_history:
            return {"total": 0, "average_time_ms": 0}
        
        total_time = sum(h["time_ms"] for h in self.handover_history)
        avg_time = total_time / len(self.handover_history)
        
        return {
            "total_handovers": len(self.handover_history),
            "average_time_ms": round(avg_time, 2),
            "success_rate": 100.0  
        }