#!/usr/bin/env python3
from http.server import HTTPServer, BaseHTTPRequestHandler
import os, urllib.parse, subprocess

class ZabenHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html; charset=utf-8')
        self.end_headers()
        html = '''
<!DOCTYPE html>
<html dir="rtl">
<head><title>🇯🇴 محمد الزبن JordanStrike v15</title>
<style>body{background:linear-gradient(135deg,#0f0f23,#1a1a2e);color:#00ff88;font-family:Tajawal;padding:50px}
h1{font-size:4em;text-align:center;background:linear-gradient(45deg,#00ff88,#ffaa00);-webkit-background-clip:text;-webkit-text-fill-color:transparent}
.btn{padding:20px 40px;background:#00ff88;color:#000;border:none;border-radius:50px;font-size:1.2em;cursor:pointer;margin:20px}
input{padding:20px;background:rgba(255,255,255,0.1);border:2px solid #00ff88;border-radius:50px;color:#fff;font-size:1.2em;width:400px}</style>
</head>
<body>
<h1>🚀 محمد الزبن JordanStrike Enterprise</h1>
<div style="font-size:2em;color:#ffaa00;text-align:center">👨‍💻 المطور والمبرمج الأردني الأول</div>

<div style="text-align:center">
<input id="target" placeholder="scanme.nmap.org">
<button class="btn" onclick="scan()">🔥 فحص محمد الزبن</button>
<button class="btn" onclick="marketplace()" style="background:#ffaa00">🏪 Marketplace</button>
</div>

<script>
function scan(){window.location='/scan?target='+document.getElementById('target').value}
function marketplace(){window.open('http://localhost:3000')}
</script>
</body>
</html>'''
        self.wfile.write(html.encode('utf-8'))

print("🇯🇴 Dashboard → http://localhost:8080")
HTTPServer(('0.0.0.0', 8080), ZabenHandler).serve_forever()
