#!/usr/bin/env python3
"""
Application principale du middleware IoT
"""
import argparse
from middleware import IoTMiddleware
from demo.real_demo import real_demo
from demo.scenario_demo import scenario_demo

def main():
    parser = argparse.ArgumentParser(description="Middleware IoT pour réseaux hétérogènes")
    parser.add_argument("--demo", choices=["basic", "scenario", "interactive"], 
                       default="interactive", help="Type de démonstration")
    parser.add_argument("--messages", type=int, default=5, 
                       help="Nombre de messages à envoyer (mode interactif)")
    
    args = parser.parse_args()
    
    print("="*60)
    print("🌐 MIDDLEWARE IoT - COMMUNICATION HÉTÉROGÈNE")
    print("="*60)
    
    if args.demo == "basic":
        basic_demo()
    elif args.demo == "scenario":
        scenario_demo()
    else:
        interactive_mode(args.messages)

def interactive_mode(message_count: int):
    """Mode interactif pour tester manuellement"""
    from middleware import IoTMiddleware
    
    middleware = IoTMiddleware()
    
    print("\n🎮 MODE INTERACTIF")
    print("-"*60)
    print("Commandes disponibles:")
    print("  send <message> [priority] [battery] [location]")
    print("  stats - Afficher les statistiques")
    print("  dashboard - Afficher le tableau de bord")
    print("  fail <network> - Simuler panne réseau")
    print("  exit - Quitter")
    print("-"*60)
    
    for i in range(message_count):
        cmd = input(f"\n[{i+1}/{message_count}] > ").strip().split()
        
        if not cmd:
            continue
            
        if cmd[0] == "exit":
            break
        elif cmd[0] == "stats":
            stats = middleware.get_statistics()
            for key, value in stats.items():
                print(f"{key}: {value}")
        elif cmd[0] == "dashboard":
            middleware.print_dashboard()
        elif cmd[0] == "fail" and len(cmd) > 1:
            middleware.simulate_network_failure(cmd[1])
        elif cmd[0] == "send" and len(cmd) > 1:
            message = cmd[1]
            priority = cmd[2] if len(cmd) > 2 else "low"
            battery = float(cmd[3]) if len(cmd) > 3 else 100.0
            location = cmd[4] if len(cmd) > 4 else "indoor"
            
            result = middleware.send(message, priority, battery, location)
            print(f"Résultat: {result}")
        else:
            print("Commande invalide. Tapez 'help' pour les commandes.")
    
    # Afficher le rapport final
    print("\n" + "="*60)
    print("📊 RAPPORT FINAL")
    print("="*60)
    middleware.print_dashboard()
    middleware.energy.print_report()

if __name__ == "__main__":
    main()