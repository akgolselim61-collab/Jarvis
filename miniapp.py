import os
from flask import Flask, jsonify, render_template_string, request

app = Flask(__name__)

HTML_PAGE = """<!DOCTYPE html>
<html lang="tr">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Jarvis Mini App</title>
  <script src="https://telegram.org/js/telegram-web-app.js"></script>
  <style>
    body {
      font-family: Arial, sans-serif;
      background: #111318;
      color: #f3f4f6;
      margin: 0;
      padding: 20px;
    }
    .card {
      max-width: 460px;
      margin: 0 auto;
      background: #1b1f27;
      border: 1px solid #2b313d;
      border-radius: 14px;
      padding: 20px;
    }
    h1 {
      font-size: 20px;
      margin: 0 0 8px 0;
    }
    p {
      color: #9ca3af;
      font-size: 14px;
      margin: 0 0 16px 0;
    }
    input, button {
      width: 100%;
      box-sizing: border-box;
      padding: 12px;
      border-radius: 10px;
      font-size: 14px;
      margin-bottom: 10px;
    }
    input {
      background: #111318;
      color: #fff;
      border: 1px solid #374151;
    }
    button {
      background: #2563eb;
      color: #fff;
      border: none;
      font-weight: bold;
      cursor: pointer;
    }
    .status {
      font-size: 13px;
      color: #34d399;
      min-height: 18px;
      word-break: break-word;
    }
  </style>
</head>
<body>
  <div class="card">
    <h1>Jarvis Mini App</h1>
    <p>Panel aktif. İsteğini gönder veya bota veri aktar.</p>
    <input id="cmdInput" type="text" placeholder="Örn: durum veya işlem kodu..." />
    <button onclick="sendAction()">Gönder</button>
    <div id="status" class="status"></div>
  </div>

  <script>
    const tg = window.Telegram && window.Telegram.WebApp ? window.Telegram.WebApp : null;
    if (tg) {
      tg.ready();
      tg.expand();
    }

    async function sendAction() {
      const val = document.getElementById("cmdInput").value.trim();
      const statusEl = document.getElementById("status");
      if (!val) {
        statusEl.textContent = "Önce bir metin gir.";
        return;
      }
      statusEl.textContent = "Gönderiliyor...";
      try {
        const res = await fetch("/api/action", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ action: val })
        });
        const data = await res.json();
        statusEl.textContent = data.message || "Tamamlandı.";
        if (tg) {
          tg.sendData(JSON.stringify({ action: val }));
        }
      } catch (e) {
        statusEl.textContent = "Bağlantı hatası: " + e.message;
      }
    }
  </script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML_PAGE)

@app.route("/api/action", methods=["POST"])
def api_action():
    data = request.get_json(silent=True) or {}
    action = data.get("action", "")
    return jsonify({"ok": True, "message": f"Alındı: {action}"})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="0.0.0.0", port=port, debug=False)
  
