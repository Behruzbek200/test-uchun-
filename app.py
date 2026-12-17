import os
from flask import Flask, Response, render_template_string

app = Flask(__name__)

# HTML shablon (asosiy sahifa)
HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="uz">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <!-- Monetag saytni tasdiqlash meta-tegi -->
    <meta name="monetag" content="0c388b929e22b84b8f65ae0003d5445e">
    <title>Kompyuter tarmoqlari</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            min-height: 100vh;
            margin: 0;
            background-color: #f4f6f9;
            color: #222;
            text-align: center;
            padding: 20px;
        }
        .card {
            background: #fff;
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
            max-width: 420px;
            width: 100%;
        }
        h1 {
            font-size: 22px;
            margin-bottom: 10px;
        }
        p {
            font-size: 15px;
            color: #555;
            line-height: 1.5;
        }
        .btn {
            display: inline-block;
            margin-top: 15px;
            padding: 12px 24px;
            background: #007bff;
            color: #fff;
            border: none;
            border-radius: 8px;
            font-size: 15px;
            cursor: pointer;
            text-decoration: none;
        }
    </style>

    <!-- SHU YERGA MONETAG (yoki boshqa tarmoq) BERGAN <script> REKLAMA KODINI QO'YING -->

</head>
<body>
    <div class="card">
        <h1>Sayt muvaffaqiyatli ishlayapti</h1>
        <p>Push bildirishnomalar va reklama tizimi ulangan. Agar brauzer ruxsat so'rasa, <b>Allow</b> tugmasini bosing.</p>
        <button class="btn" onclick="location.reload()">Sahifani yangilash</button>
    </div>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

# Monetag Push Notifications uchun Service Worker (/sw.js)
@app.route('/sw.js')
def service_worker():
    js_code = """self.options = {
    "domain": "5gvci.com",
    "zoneId": 11991413
}
self.lary = ""
importScripts('https://5gvci.com/act/files/service-worker.min.js?r=sw')"""
    return Response(js_code, mimetype='application/javascript')

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
  
