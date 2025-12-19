# demo/real_demo.py
import psutil
import time
from middleware import IoTMiddleware

def get_real_data():
    """Récupère des données RÉELLES de ton PC"""
    # 1. CPU usage
    cpu_percent = psutil.cpu_percent()
    
    # 2. Mémoire utilisée
    memory = psutil.virtual_memory()
    
    # 3. Température (si disponible)
    try:
        temps = psutil.sensors_temperatures()
        if 'coretemp' in temps:
            temp = temps['coretemp'][0].current
        else:
            temp = 40 + cpu_percent/2  # Simulation basée sur CPU
    except:
        temp = 40.0
    
    return {
        "cpu": cpu_percent,
        "memory": memory.percent,
        "temperature": temp
    }

def real_demo():
    print("🎬 DÉMO AVEC DONNÉES RÉELLES DE TON PC")
    print("="*50)
    
    middleware = IoTMiddleware()
    
    for i in range(10):
        # 1. Récupère des données RÉELLES
        data = get_real_data()
        
        # 2. Crée le message
        message = f"CPU: {data['cpu']:.1f}% | Mémoire: {data['memory']:.1f}% | Temp: {data['temperature']:.1f}°C"
        
        # 3. Détermine la priorité
        if data['temperature'] > 70 or data['cpu'] > 80:
            priority = "high"
            message = f"🚨 {message}"
        else:
            priority = "low"
        
        # 4. Envoie via le middleware
        print(f"\n📊 Données RÉELLES #{i+1}:")
        result = middleware.send(message, priority, battery_level=100-data['cpu'])
        
        time.sleep(2)
    
    middleware.print_dashboard()

real_demo()