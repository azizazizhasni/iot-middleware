from typing import Dict, Any, Optional
from .policy import NetworkPolicy, MessageContext, MessagePriority
from .handover import HandoverManager
from .energy import EnergyManager
from .adapters import WiFiMQTTAdapter as WiFiAdapter, LoRaAdapter, BLEAdapter

class IoTMiddleware:
    """Cœur principal du middleware - Coordinateur de tous les modules"""
    
    def __init__(self):
        # Initialisation des modules
        self.policy = NetworkPolicy()
        self.handover = HandoverManager()
        self.energy = EnergyManager()
        
        # Initialisation des adapters
        self.adapters: Dict[str, Any] = {
            "WiFi": WiFiAdapter(),
            "LoRa": LoRaAdapter(),
            "BLE": BLEAdapter()
        }
        
        # Connexion initiale
        self._init_adapters()
        
        # État
        self.current_network = "WiFi"
        self.message_count = 0
        self.failed_transmissions = 0
        
        print("✅ Middleware IoT initialisé")
        print(f"   Réseaux disponibles: {list(self.adapters.keys())}")
    
    def _init_adapters(self):
        """Initialise et connecte tous les adapters"""
        print("Initialisation des réseaux...")
        for name, adapter in self.adapters.items():
            try:
                if name == "BLE":
                    adapter.pair()  # BLE nécessite appairage
                else:
                    adapter.connect()
                print(f"   {name}: ✅")
            except Exception as e:
                print(f"   {name}: ❌ ({e})")
    
    def send(self, data: str, 
             priority: str = "low",
             battery_level: float = 100.0,
             location: str = "indoor") -> Dict[str, Any]:
        """
        Méthode principale d'envoi de données
        
        Args:
            data: Données à envoyer (string)
            priority: "low", "medium", "high"
            battery_level: Niveau batterie (0-100)
            location: Localisation ("indoor", "outdoor", "remote")
            
        Returns:
            Résultat de la transmission
        """
        
        self.message_count += 1
        print(f"\n📤 Message #{self.message_count}: {data[:50]}...")
        
        # 1. PRÉPARATION du contexte
        context = MessageContext(
            data_size=len(data.encode()),
            priority=MessagePriority(priority),
            battery_level=battery_level,
            location=location
        )
        
        # 2. DÉTECTION des réseaux disponibles
        available_networks = self._get_available_networks()
        print(f"   Réseaux disponibles: {available_networks}")
        
        # 3. DÉCISION du réseau (Policy Manager)
        networks_metrics = {name: adapter.get_metrics() 
                          for name, adapter in self.adapters.items()}
        
        chosen_network = self.policy.choose_network(
            available_networks, context, networks_metrics
        )
        
        if not chosen_network:
            self.failed_transmissions += 1
            return {
                "success": False,
                "message": "Aucun réseau adapté disponible",
                "network": None
            }
        
        print(f"   Choix algorithme: {chosen_network}")
        
        # 4. HANDOVER si nécessaire
        if chosen_network != self.current_network:
            handover_result = self.handover.execute(
                self.current_network, chosen_network, self.adapters
            )
            
            if not handover_result["success"]:
                # Fallback: utiliser réseau actuel
                print(f"   ⚠️  Handover échoué, utilisation de {self.current_network}")
                chosen_network = self.current_network
            else:
                self.current_network = chosen_network
        
        # 5. ENVOI via l'adapter
        adapter = self.adapters[chosen_network]
        send_result = adapter.send(data.encode())
        
        # 6. ENREGISTREMENT énergétique
        if send_result["success"]:
            self.energy.record_transmission(
                network=chosen_network,
                energy_mas=send_result["energy_used"],
                data_size=context.data_size,
                message_type=priority
            )
        else:
            self.failed_transmissions += 1
            
            # Gestion d'erreur: réessai avec autre réseau
            print(f"   ❌ Échec transmission, tentative de secours...")
            context.retry_count += 1
            available_networks.remove(chosen_network)
            
            # Nouveau choix
            backup_network = self.policy.choose_network(
                available_networks, context, networks_metrics
            )
            if backup_network:
                print(f"   🔄 Réessai sur {backup_network}")
                return self.send(data, priority, battery_level, location)
        
        # 7. RETOUR du résultat
        result = {
            "success": send_result["success"],
            "network": chosen_network,
            "latency_ms": send_result.get("latency", 0),
            "energy_mas": send_result.get("energy_used", 0),
            "message": send_result.get("message", ""),
            "timestamp": self._get_timestamp()
        }
        
        return result
    
    def _get_available_networks(self) -> list:
        """Retourne la liste des réseaux disponibles"""
        return [name for name, adapter in self.adapters.items() 
                if adapter.is_available()]
    
    def _get_timestamp(self):
        from datetime import datetime
        return datetime.now().isoformat()
    
    def simulate_network_failure(self, network: str):
        """Simule une panne réseau (pour démonstration)"""
        print(f"\n🔥 SIMULATION PANNE: {network}")
        
        if network in self.adapters:
            # Simuler la déconnexion
            if hasattr(self.adapters[network], 'disconnect'):
                self.adapters[network].disconnect()
            
            # Si c'est le réseau actuel, handover d'urgence
            if network == self.current_network:
                new_network = self.handover.emergency_handover(network, self.adapters)
                if new_network:
                    self.current_network = new_network
    
    def get_statistics(self) -> Dict[str, Any]:
        """Retourne toutes les statistiques"""
        policy_stats = self.policy.get_statistics()
        handover_stats = self.handover.get_statistics()
        energy_stats = self.energy.calculate_savings()
        network_stats = self.energy.get_network_stats()
        
        return {
            "messages": {
                "total": self.message_count,
                "failed": self.failed_transmissions,
                "success_rate": ((self.message_count - self.failed_transmissions) / self.message_count * 100 
                               if self.message_count > 0 else 0)
            },
            "current_network": self.current_network,
            "available_networks": self._get_available_networks(),
            "policy_decisions": policy_stats,
            "handover": handover_stats,
            "energy": energy_stats,
            "networks": network_stats
        }
    
    def print_dashboard(self):
        """Affiche un tableau de bord complet"""
        print("\n" + "="*60)
        print("📊 DASHBOARD MIDDLEWARE IoT - ÉTAT DU SYSTÈME")
        print("="*60)
        
        stats = self.get_statistics()
        
        print(f"\n📈 MESSAGES:")
        print(f"  Total: {stats['messages']['total']}")
        print(f"  Échecs: {stats['messages']['failed']}")
        print(f"  Taux succès: {stats['messages']['success_rate']:.1f}%")
        
        print(f"\n🌐 RÉSEAUX:")
        print(f"  Actuel: {stats['current_network']}")
        print(f"  Disponibles: {', '.join(stats['available_networks'])}")
        
        print(f"\n🔀 HANDOVER:")
        print(f"  Total: {stats['handover'].get('total_handovers', 0)}")
        print(f"  Temps moyen: {stats['handover'].get('average_time_ms', 0)}ms")
        
        print(f"\n🔋 ÉNERGIE:")
        if stats['energy']:
            print(f"  Consommée: {stats['energy']['actual_energy_mas']} mAs")
            print(f"  Économies: {stats['energy']['savings_percent']}%")
        
        print("\n📡 USAGE DES RÉSEAUX:")
        if stats['networks']:
            for network, data in stats['networks'].items():
                usage = (data['message_count'] / stats['messages']['total'] * 100 
                        if stats['messages']['total'] > 0 else 0)
                bar = "█" * int(usage / 5)
                print(f"  {network:6} {bar:20} {usage:.1f}% ({data['message_count']})")
        
        print("="*60)