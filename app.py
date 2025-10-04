import requests
from flask import Flask
import datetime

app = Flask(__name__)

API_KEY = "eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJwYWJsb2FtMjMwMTA0QGdtYWlsLmNvbSIsImp0aSI6ImY5YmQ5MzYxLTk1NjYtNDJlZi1hYzIyLWM2MGU2NzBhYWU5NCIsImlzcyI6IkFFTUVUIiwiaWF0IjoxNzU5NTkyNDUzLCJ1c2VySWQiOiJmOWJkOTM2MS05NTY2LTQyZWYtYWMyMi1jNjBlNjcwYWFlOTQiLCJyb2xlIjoiIn0.S4lxpKOk4dVoyOnMzWoz41bCuKwxqz8Rh72EuPxRy4Q"   # 🔑 Sustituye por tu clave de AEMET
CITY_ID = "23050"             # Jaén

@app.route("/")
def index():
    # Llamada inicial
    url = f"https://opendata.aemet.es/opendata/api/observacion/municipio/{CITY_ID}/?api_key={API_KEY}"
    data_resp = requests.get(url).json()

    # Descarga de datos reales
    data_url = data_resp["datos"]
    obs_data = requests.get(data_url).json()[-1]

    # Extrae valores
    temp = obs_data.get("ta", "—")
    estado = obs_data.get("estadoCielo", "—")
    humedad = obs_data.get("hr", "—")
    hora = obs_data.get("fint", "")[-5:]

    html = f"""
    <html>
    <head>
        <meta http-equiv="refresh" content="1800">
        <style>
            body {{
                font-family: sans-serif;
                background: #f8fafc;
                color: #222;
                text-align: center;
                padding: 20px;
            }}
            .card {{
                display: inline-block;
                background: white;
                border-radius: 20px;
                box-shadow: 0 2px 10px rgba(0,0,0,0.1);
                padding: 20px 40px;
            }}
            h1 {{ font-size: 2em; margin-bottom: .3em; }}
            p {{ margin: 0.2em; }}
        </style>
    </head>
    <body>
        <div class="card">
            <h1>🌤 Tiempo en Jaén</h1>
            <p><strong>Temperatura:</strong> {temp} °C</p>
            <p><strong>Estado del cielo:</strong> {estado}</p>
            <p><strong>Humedad:</strong> {humedad}%</p>
            <p style="font-size: 0.9em; color: gray;">Actualizado a las {hora} h</p>
        </div>
    </body>
    </html>
    """
    return html

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

