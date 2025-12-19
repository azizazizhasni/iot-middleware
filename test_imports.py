# test_imports.py
try:
    from middleware import IoTMiddleware
    print("✅ middleware importé")
    
    from middleware.adapters import WiFiAdapter, LoRaAdapter, BLEAdapter
    print("✅ adapters importés")
    
    import paho.mqtt.client as mqtt
    print("✅ paho-mqtt importé")
    
    import flask
    print("✅ flask importé")
    
    print("\n🎉 TOUS LES IMPORTS FONCTIONNENT !")
    
except ImportError as e:
    print(f"❌ Erreur: {e}")