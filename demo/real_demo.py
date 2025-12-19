# demo/real_demo.py
import psutil
import time
from middleware import IoTMiddleware

def get_real_data():

    cpu_percent = psutil.cpu_percent()
    
    memory = psutil.virtual_memory()
    
    try:
        temps = psutil.sensors_temperatures()
        if 'coretemp' in temps:
            temp = temps['coretemp'][0].current
        else:
            temp = 40 + cpu_percent/2  
    except:
        temp = 40.0
    
    return {
        "cpu": cpu_percent,
        "memory": memory.percent,
        "temperature": temp
    }

def real_demo():
    print(" DÉMO AVEC DONNÉES RÉELLES DE TON PC")
    print("="*50)
    
    middleware = IoTMiddleware()
    
    for i in range(10):

        data = get_real_data()
        
        
        message = f"CPU: {data['cpu']:.1f}% | Mémoire: {data['memory']:.1f}% | Temp: {data['temperature']:.1f}°C"
        
        
        if data['temperature'] > 70 or data['cpu'] > 80:
            priority = "high"
            message = f" {message}"
        else:
            priority = "low"
        
        
        print(f"\n Données RÉELLES #{i+1}:")
        result = middleware.send(message, priority, battery_level=100-data['cpu'])
        
        time.sleep(2)
    
    middleware.print_dashboard()

real_demo()