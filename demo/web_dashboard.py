from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello():
    return '''
    <h1>Middleware IoT Dashboard</h1>
    <p>✅ WiFi: Connecté</p>
    <p>✅ LoRa: Prêt</p>
    <p>✅ BLE: Appairé</p>
    <p>📊 Économie énergie: 80%</p>
    '''

if __name__ == '__main__':
    app.run(debug=True, port=5000)