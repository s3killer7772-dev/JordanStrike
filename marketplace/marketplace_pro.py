from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return '''
<!DOCTYPE html>
<html dir="rtl">
<head><title>🇯🇴 محمد الزبن PTaaS</title>
<style>body{{background:#0a0a1a;color:#00ff88;font-family:Tajawal;padding:50px;text-align:center}}
.plan{{background:rgba(0,255,136,0.1);padding:40px;margin:30px;border-radius:25px;border:3px solid #00ff88;display:inline-block;width:350px}}
.price{{font-size:3em;color:#ffaa00;font-weight:bold}}</style></head>
<body>
<h1 style="font-size:4em">🚀 محمد الزبن PTaaS Marketplace</h1>
<h2 style="color:#ffaa00">70% أرخص من Cobalt Strike</h2>

<div class="plan">
<h3>💎 Starter $19/شهر</h3><div class="price">$19</div><p>25 scans + 10 modules</p>
</div><div class="plan">
<h3>⭐ Pro $49/شهر</h3><div class="price">$49</div><p>Unlimited + 50 modules</p>
</div><div class="plan">
<h3>👑 Enterprise $199/شهر</h3><div class="price">$199</div><p>Custom C2 + White-label</p>
</div>
</body>
</html>'''

if __name__ == '__main__':
    print("🇯🇴 Marketplace → http://localhost:5000")
    app.run(host='0.0.0.0', port=5000)
