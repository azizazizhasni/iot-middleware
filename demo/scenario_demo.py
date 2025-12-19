#!/usr/bin/env python3
"""
Démonstration avec scénarios complexes
"""
from middleware import IoTMiddleware
import time
import random

def scenario_demo():
    print("="*70)
    print(" DÉMONSTRATION AVANCÉE - SCÉNARIOS RÉELS")
    print("="*70)
    
    middleware = IoTMiddleware()
    
    print("\n Simulation d'un capteur environnemental IoT...")
    print("   (Durée: 2 minutes, messages toutes les 10 secondes)")
    print("-"*70)
    
    
    temperatures = [22.0]
    humidities = [45.0]
    
    for i in range(12):  
        
        temp_change = random.uniform(-1.0, 1.0)
        humidity_change = random.uniform(-5.0, 5.0)
        
        current_temp = temperatures[-1] + temp_change
        current_humidity = humidities[-1] + humidity_change
        
        temperatures.append(current_temp)
        humidities.append(current_humidity)
        
        
        if current_temp > 28.0:
            priority = "high"
            message = f" TEMPÉRATURE CRITIQUE: {current_temp:.1f}°C"
        elif current_humidity > 80.0:
            priority = "medium"
            message = f"  Humidité élevée: {current_humidity:.1f}%"
        else:
            priority = "low"
            message = f" Temp: {current_temp:.1f}°C |  Hum: {current_humidity:.1f}%"
        
        
        battery = max(10, 100 - (i * 7))
        
        
        locations = ["indoor", "outdoor", "remote"]
        location = locations[i % 3]
        
        print(f"\n[{i+1}/12] {location.upper()} |  {battery}%")
        result = middleware.send(message, priority, battery, location)
        
        
        if random.random() < 0.15:  
            failed_net = random.choice(["WiFi", "LoRa", "BLE"])
            middleware.simulate_network_failure(failed_net)
        
        time.sleep(2)  
    
    
    print("\n" + "="*70)
    print("📊 RÉSULTATS DE LA SIMULATION")
    print("="*70)
    
    middleware.print_dashboard()
    
    
    middleware.energy.print_report()

if __name__ == "__main__":
    scenario_demo()