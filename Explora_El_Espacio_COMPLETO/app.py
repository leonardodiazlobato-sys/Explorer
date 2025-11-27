
from flask import Flask, render_template_string, request, jsonify
import requests
from datetime import date

app = Flask(__name__)

NASA_KEYS = [
    "S7nGQs5bLuhKAKYB38FcnkiR6KVLVz12rcUTdH6Q",
    "xSacboim3hveyNYZBgsYBUYK2OdIZXplhw9guSP2"
]

TODAY = date.today().isoformat()

HTML = '''
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Explora el Espacio</title>
</head>
<body>
<h1>Explora el Espacio</h1>
<h3>Del cosmos a tu pantalla, un día a la vez</h3>
<p>Esta es la versión backend con Flask.</p>
</body>
</html>
'''

def fetch_apod_from_nasa(date_str):
    for key in NASA_KEYS:
        try:
            r = requests.get(
                "https://api.nasa.gov/planetary/apod",
                params={"api_key": key, "date": date_str},
                timeout=10
            )
            if r.status_code == 200:
                return r.json()
        except:
            continue
    raise Exception("No se pudo obtener información desde la NASA")

@app.route("/")
def index():
    return render_template_string(HTML, today=TODAY)

@app.route("/api/apod")
def api_apod():
    date_str = request.args.get("date")
    apod = fetch_apod_from_nasa(date_str)
    return jsonify(apod)

if __name__ == "__main__":
    app.run(debug=True)
