# Middleware de Communication pour Réseaux IoT Hétérogènes

## 1. Description du projet
Ce projet implémente un **middleware IoT** permettant à des dispositifs embarqués de communiquer de manière transparente à travers différents réseaux : **WiFi, LoRa, BLE et Zigbee**.  
Le middleware offre :
- une **API unifiée** pour les applications,
- un **handover automatique** entre réseaux,
- une **optimisation de la consommation énergétique**,
- la **gestion des priorités et politiques de communication**.

---

## 2. Objectifs
- Masquer la complexité des protocoles IoT pour les applications.
- Décider dynamiquement du réseau optimal selon : RSSI, latence, fiabilité et énergie.
- Gérer automatiquement le **handover** entre réseaux.
- Fournir une **API simple et réutilisable** pour les applications IoT.
- Mesurer et comparer les performances et la consommation énergétique sur différents réseaux.

---

## 3. Architecture

Application
↓
Unified API (Middleware API)
↓
Core Middleware
├─ Connection Manager
├─ Policy Engine
├─ Handover Manager
└─ Power Manager
↓
Protocol Adapters
├─ WiFi Adapter (MQTT)
├─ LoRa Adapter
├─ BLE Adapter
└─ Zigbee Adapter
↓
Radio Hardware (ESP32, LoRa SX127x, etc.)

yaml
Copier le code

---

## 4. Structure du projet

iot-middleware/
│
├── middleware/
│ ├── core.py
│ ├── policy.py
│ ├── handover.py
│ └── adapters/
│ ├── wifi_adapter.py
│ ├── lora_adapter.py
│ ├── ble_adapter.py
│ └── zigbee_adapter.py
│
├── tests/
│ └── test_sending.py
│
├── app.py
└── requirements.txt

---

## 5. Installation

1. Cloner le dépôt :

```bash
git clone <url-du-projet>
cd iot-middleware
Créer et activer l’environnement virtuel :

Windows PowerShell :

powershell

python -m venv venv
.\venv\Scripts\Activate.ps1

Linux / Mac :
bash

python3 -m venv venv
source venv/bin/activate
Installer les dépendances :

powershell
pip install --upgrade pip
pip install -r requirements.txt

