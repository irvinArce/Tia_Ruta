from flask import Flask, render_template, request, jsonify
import time

app = Flask(__name__)

# --- RUTA 1: LANDING PAGE ---
# Esta es la página de inicio (Actividad 1)
@app.route('/')
def home():
    return render_template('index.html')

# --- RUTA 2: EL MAPA ---
# Esta es la página interactiva (Actividades 2, 3 y 4)
@app.route('/mapa')
def mapa():
    return render_template('mapa.html')

# --- RUTA 3: GUARDAR PUNTO (API) ---
# Esta ruta no devuelve una página, sino datos (JSON)
@app.route('/guardar_punto', methods=['POST'])
def guardar_punto():
    # Obtenemos los datos enviados por el 'fetch' de JS
    data = request.get_json()
    lat = data.get('latitude')
    lng = data.get('longitude')

    # Simulamos un retraso de red de 1.5 segundos (Actividad 3)
    # Esto es para que el usuario pueda ver el "spinner" de carga
    time.sleep(1.5)

    # Log en la consola del servidor para verificar que llegan los datos
    print(f"Punto recibido para guardar: Latitud {lat}, Longitud {lng}")

    # Respondemos con un éxito
    return jsonify({
        "status": "success",
        "message": "Punto guardado en la base de datos (simulado)",
        "coordenadas": {"lat": lat, "lng": lng}
    })

# --- INICIO DEL SERVIDOR ---
if __name__ == '__main__':
    # debug=True permite que el servidor se reinicie solo al detectar cambios
    app.run(debug=True)