from dataclasses import dataclass
from typing import Dict, List
from datetime import datetime

@dataclass
class EnergyRecord:
    """Enregistrement de consommation énergétique"""
    timestamp: str
    network: str
    energy_mas: float  # milliampères-secondes
    data_size: int
    message_type: str

class EnergyManager:
    """Gestionnaire de consommation énergétique"""
    
    def __init__(self):
        self.records: List[EnergyRecord] = []
        self.total_energy = 0.0  # en mAs
        
    def record_transmission(self, network: str, energy_mas: float, 
                          data_size: int, message_type: str = "data"):
        """Enregistre une transmission"""
        record = EnergyRecord(
            timestamp=datetime.now().isoformat(),
            network=network,
            energy_mas=energy_mas,
            data_size=data_size,
            message_type=message_type
        )
        
        self.records.append(record)
        self.total_energy += energy_mas
        
        print(f"[Energy] 🔋 Consommation: {energy_mas:.2f} mAs sur {network}")
        print(f"         Total: {self.total_energy:.2f} mAs")
    
    def calculate_savings(self, baseline_network: str = "WiFi") -> Dict[str, float]:
        """
        Calcule les économies par rapport à l'utilisation d'un seul réseau
        
        Args:
            baseline_network: Réseau de référence (généralement le plus gourmand)
            
        Returns:
            Dictionnaire avec pourcentages d'économie
        """
        if not self.records:
            return {}
        
        # Consommation actuelle
        actual_energy = self.total_energy
        
        # Consommation si on utilisait toujours le réseau de référence
        baseline_power = {
            "WiFi": 100.0,  # mA
            "LoRa": 10.0,
            "BLE": 20.0
        }
        
        # Calcul temps total de transmission
        total_time_ms = sum(
            record.energy_mas / baseline_power.get(record.network, 100) * 1000
            for record in self.records
        )
        
        # Énergie si tout était sur le réseau de référence
        baseline_energy = (baseline_power[baseline_network] * total_time_ms) / 1000
        
        # Calcul économies
        savings = baseline_energy - actual_energy
        savings_percent = (savings / baseline_energy) * 100 if baseline_energy > 0 else 0
        
        return {
            "actual_energy_mas": round(actual_energy, 2),
            "baseline_energy_mas": round(baseline_energy, 2),
            "savings_mas": round(savings, 2),
            "savings_percent": round(savings_percent, 2),
            "total_messages": len(self.records)
        }
    
    def get_network_stats(self) -> Dict[str, Dict]:
        """Retourne les statistiques par réseau"""
        stats = {}
        
        for record in self.records:
            if record.network not in stats:
                stats[record.network] = {
                    "total_energy": 0.0,
                    "message_count": 0,
                    "total_data": 0
                }
            
            stats[record.network]["total_energy"] += record.energy_mas
            stats[record.network]["message_count"] += 1
            stats[record.network]["total_data"] += record.data_size
        
        # Arrondir les valeurs
        for network in stats:
            stats[network]["total_energy"] = round(stats[network]["total_energy"], 2)
            stats[network]["avg_energy_per_message"] = round(
                stats[network]["total_energy"] / stats[network]["message_count"], 2
            )
        
        return stats
    
    def print_report(self):
        """Affiche un rapport détaillé"""
        print("\n" + "="*50)
        print("📊 RAPPORT DE CONSOMMATION ÉNERGÉTIQUE")
        print("="*50)
        
        savings = self.calculate_savings()
        if savings:
            print(f"Énergie totale: {savings['actual_energy_mas']} mAs")
            print(f"Si tout en WiFi: {savings['baseline_energy_mas']} mAs")
            print(f"Économies: {savings['savings_mas']} mAs")
            print(f"Pourcentage: {savings['savings_percent']}%")
        
        print("\nPar réseau:")
        network_stats = self.get_network_stats()
        for network, data in network_stats.items():
            print(f"  {network:10}: {data['message_count']} messages")
            print(f"            {data['total_energy']} mAs")
            print(f"            Moyenne: {data['avg_energy_per_message']} mAs/msg")
        
        print("="*50)