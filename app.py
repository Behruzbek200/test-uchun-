import os
from flask import Flask, Response, render_template_string

app = Flask(__name__)

# 1. Service Worker (sw.js) - Sayt yopiq bo'lsa ham push-bildirishnoma ishlashi uchun
SW_CONTENT = """self.options = {
    "domain": "3nbf4.com",
    "zoneId": 12509991
}
self.lary = ""
importScripts('https://3nbf4.com/act/files/service-worker.min.js?r=sw');
"""

@app.route("/sw.js")
def service_worker():
    return Response(SW_CONTENT, mimetype="application/javascript")


# 2. Asosiy sahifa (HTML) - Faqat Push skripti ulangan (Popunder/MultiTag olib tashlangan)
HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="uz">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Ma'lumotlar bazasi</title>

    <!-- Monetag Push Notifications skripti -->
    <script src="https://5gvci.com/act/files/tag.min.js?z=12513184" data-cfasync="false" async></script>

    <style>
        body {
            font-family: Arial, sans-serif;
            background: #f4f6f9;
            margin: 0;
            padding: 20px;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 90vh;
        }
        .card {
            background: #ffffff;
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
            max-width: 500px;
            width: 100%;
            text-align: center;
        }
        h1 {
            color: #222;
            margin-bottom: 10px;
        }
        p {
            color: #555;
            line-height: 1.6;
        }
    </style>
</head>
<body>
    <div class="card">
        <h1>Xush kelibsiz!</h1>
        <p>Saytingiz muvaffaqiyatli ishlamoqda va Monetag Push tizimiga ulangan.</p>
    </div>

    <!-- Service Worker (sw.js) ni brauzerda ro'yxatdan o'tkazish -->
    <script>
        if ('serviceWorker' in navigator) {
            navigator.serviceWorker.register('/sw.js')
                .then(function(reg) {
                    console.log('SW registered:', reg.scope);
                })
                .catch(function(err) {
                    console.log('SW error:', err);
                });
        }
    </script>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(HTML_TEMPLATE)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
    
