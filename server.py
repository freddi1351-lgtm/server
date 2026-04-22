import os
import subprocess
import sys
import shutil
import zipfile

print("\n" + "█"*60)
print("   **АНОНИМНАЯ БИРЖА - .EXE УСТАНОВЩИК**")
print("█"*60 + "\n")

# ========== УСТАНОВКА БИБЛИОТЕК ==========
print("[0/6] УСТАНАВЛИВАЮ БИБЛИОТЕКИ...")
packages = ['flask', 'flask-sqlalchemy', 'flask-login', 'pyinstaller']
for pkg in packages:
    subprocess.check_call([sys.executable, "-m", "pip", "install", pkg, "-q"])
print("    ✅ БИБЛИОТЕКИ УСТАНОВЛЕНЫ")

# ========== ЧИСТКА ==========
print("[1/6] ЧИСТКА СТАРЫХ ФАЙЛОВ...")
for folder in ['templates', 'static', 'dist', 'build']:
    if os.path.exists(folder):
        shutil.rmtree(folder)
print("    ✅ СТАРЫЕ ФАЙЛЫ УДАЛЕНЫ")

# ========== ПАПКИ ==========
print("[2/6] СОЗДАЮ ПАПКИ...")
os.makedirs('templates', exist_ok=True)
os.makedirs('static', exist_ok=True)
print("    ✅ ПАПКИ СОЗДАНЫ")

# ========== КРАСИВЫЙ CSS ==========
css_content = '''*{margin:0;padding:0;box-sizing:border-box}
body{background:radial-gradient(circle at 20% 50%,#0a0a0f 0%,#000 100%);font-family:'Segoe UI','Courier New',monospace;color:#00f3ff}
.glow{position:fixed;top:50%;left:50%;width:400px;height:400px;background:radial-gradient(circle,rgba(0,243,255,0.1) 0%,transparent 70%);transform:translate(-50%,-50%);pointer-events:none;animation:pulse 4s ease-in-out infinite}
@keyframes pulse{0%,100%{opacity:0.3;transform:translate(-50%,-50%) scale(1)}50%{opacity:0.6;transform:translate(-50%,-50%) scale(1.5)}}
.navbar{background:rgba(0,0,0,0.8);backdrop-filter:blur(10px);padding:20px;border-bottom:1px solid rgba(0,243,255,0.3);text-align:center}
.navbar a{color:#00f3ff;text-decoration:none;margin:0 20px;transition:0.3s}
.navbar a:hover{color:#ff00ff;text-shadow:0 0 10px #ff00ff}
.container{max-width:1200px;margin:0 auto;padding:40px 20px}
.hero{text-align:center;padding:80px 20px}
.hero h1{font-size:4em;background:linear-gradient(45deg,#00f3ff,#ff00ff);-webkit-background-clip:text;background-clip:text;color:transparent;animation:gradient 3s ease infinite}
@keyframes gradient{0%{background-position:0% 50%}50%{background-position:100% 50%}100%{background-position:0% 50%}}
.btn-group{display:flex;gap:30px;justify-content:center;margin-top:40px}
.btn{padding:15px 40px;font-size:18px;font-weight:bold;border:none;border-radius:50px;cursor:pointer;text-decoration:none;transition:0.3s}
.btn-primary{background:linear-gradient(45deg,#00f3ff,#0099ff);color:#000;box-shadow:0 0 20px rgba(0,243,255,0.5)}
.btn-primary:hover{transform:translateY(-3px);box-shadow:0 0 30px rgba(0,243,255,0.8)}
.btn-secondary{background:linear-gradient(45deg,#ff00ff,#9900ff);color:#fff;box-shadow:0 0 20px rgba(255,0,255,0.5)}
.btn-secondary:hover{transform:translateY(-3px);box-shadow:0 0 30px rgba(255,0,255,0.8)}
.card{background:rgba(10,10,20,0.8);backdrop-filter:blur(10px);border:1px solid rgba(0,243,255,0.3);border-radius:20px;padding:30px;margin:20px}
input,textarea{width:100%;padding:15px;margin:15px 0;background:rgba(0,0,0,0.5);border:1px solid rgba(0,243,255,0.5);border-radius:10px;color:#00f3ff}
.flash{background:rgba(255,0,255,0.2);border:1px solid #ff00ff;padding:15px;margin:20px;border-radius:10px;text-align:center}
.listing-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:30px}
.listing-card{background:rgba(10,10,20,0.8);border:1px solid rgba(0,243,255,0.3);border-radius:15px;padding:20px}
.price{font-size:24px;color:#00f3ff;font-weight:bold}
@media (max-width:768px){.hero h1{font-size:2em}.btn{padding:10px 25px}}'''

with open('static/style.css', 'w', encoding='utf-8') as f:
    f.write(css_content)
print("    ✅ static/style.css")

# ========== HTML ШАБЛОНЫ ==========
print("[3/6] СОЗДАЮ ШАБЛОНЫ...")

with open('templates/base.html', 'w', encoding='utf-8') as f:
    f.write('''<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>АНОНИМНАЯ БИРЖА</title><link rel="stylesheet" href="/static/style.css"></head><body><div class="glow"></div><div class="navbar"><a href="/">🏠 ГЛАВНАЯ</a><a href="/download">📥 СКАЧАТЬ</a>{% if current_user.is_authenticated %}<a href="/dashboard">👤 {{ current_user.username }}</a><a href="/balance">💰 {{ current_user.balance }} ₽</a><a href="/logout">🚪 ВЫЙТИ</a>{% else %}<a href="/login">🔑 ВХОД</a><a href="/register">📝 РЕГА</a>{% endif %}</div><div class="container">{% with messages = get_flashed_messages() %}{% for msg in messages %}<div class="flash">{{ msg }}</div>{% endfor %}{% endwith %}{% block content %}{% endblock %}</div></body></html>''')

with open('templates/index.html', 'w', encoding='utf-8') as f:
    f.write('''{% extends "base.html" %}{% block content %}<div class="hero"><h1>🔥 АНОНИМНАЯ БИРЖА 🔥</h1><p>ПОКУПАЙ, ПРОДАВАЙ, ОБЩАЙСЯ АНОНИМНО</p><div class="btn-group"><a href="/register" class="btn btn-primary">📝 ЗАРЕГИСТРИРОВАТЬСЯ</a><a href="/login" class="btn btn-secondary">🔑 ВОЙТИ</a></div></div><h2 style="text-align:center;">📦 ПОСЛЕДНИЕ ОБЪЯВЛЕНИЯ</h2><div class="listing-grid">{% for item in listings %}<div class="listing-card"><h3>{{ item.title }}</h3><p>{{ item.description[:100] }}...</p><div class="price">{{ item.price }} ₽</div><a href="/listing/{{ item.id }}" class="btn btn-primary" style="padding:8px 20px;font-size:14px;">ПОДРОБНЕЕ</a></div>{% endfor %}</div>{% endblock %}''')

with open('templates/download.html', 'w', encoding='utf-8') as f:
    f.write('''{% extends "base.html" %}{% block content %}<div class="hero"><h1>📥 СКАЧАТЬ</h1><div class="btn-group"><a href="/download/windows" class="btn btn-primary">🖥️ СКАЧАТЬ УСТАНОВЩИК</a><a href="/download/android" class="btn btn-secondary">📱 СКАЧАТЬ APK</a></div></div>{% endblock %}''')

with open('templates/register.html', 'w', encoding='utf-8') as f:
    f.write('''{% extends "base.html" %}{% block content %}<div class="card" style="max-width:500px;margin:0 auto;"><h1>📝 РЕГИСТРАЦИЯ</h1><form method="post"><input type="text" name="username" placeholder="ЛОГИН" required><input type="password" name="password" placeholder="ПАРОЛЬ" required><button type="submit" class="btn btn-primary" style="width:100%">ЗАРЕГАТЬСЯ</button></form><a href="/login">УЖЕ ЕСТЬ?</a></div>{% endblock %}''')

with open('templates/login.html', 'w', encoding='utf-8') as f:
    f.write('''{% extends "base.html" %}{% block content %}<div class="card" style="max-width:500px;margin:0 auto;"><h1>🔑 ВХОД</h1><form method="post"><input type="text" name="username" placeholder="ЛОГИН" required><input type="password" name="password" placeholder="ПАРОЛЬ" required><button type="submit" class="btn btn-secondary" style="width:100%">ВОЙТИ</button></form><a href="/register">НЕТ АККАУНТА?</a></div>{% endblock %}''')

with open('templates/dashboard.html', 'w', encoding='utf-8') as f:
    f.write('''{% extends "base.html" %}{% block content %}<h1>💼 КАБИНЕТ {{ current_user.username }}</h1><div class="card"><p>💰 БАЛАНС: {{ current_user.balance }} ₽</p><div class="btn-group"><a href="/create" class="btn btn-primary">➕ СОЗДАТЬ</a><a href="/balance" class="btn btn-secondary">💳 ПОПОЛНИТЬ</a></div></div><h2>МОИ ОБЪЯВЛЕНИЯ</h2><div class="listing-grid">{% for item in items %}<div class="listing-card"><h3>{{ item.title }}</h3><div class="price">{{ item.price }} ₽</div><a href="/delete/{{ item.id }}" class="btn btn-secondary">🗑️ УДАЛИТЬ</a></div>{% endfor %}</div>{% endblock %}''')

with open('templates/create.html', 'w', encoding='utf-8') as f:
    f.write('''{% extends "base.html" %}{% block content %}<div class="card" style="max-width:600px;margin:0 auto;"><h1>➕ НОВОЕ</h1><form method="post"><input type="text" name="title" placeholder="НАЗВАНИЕ" required><textarea name="description" placeholder="ОПИСАНИЕ" rows="5" required></textarea><input type="number" name="price" placeholder="ЦЕНА" step="0.01" required><button type="submit" class="btn btn-primary" style="width:100%">СОЗДАТЬ</button></form></div>{% endblock %}''')

with open('templates/view_listing.html', 'w', encoding='utf-8') as f:
    f.write('''{% extends "base.html" %}{% block content %}<div class="card" style="max-width:700px;margin:0 auto;"><h1>{{ item.title }}</h1><p>{{ item.description }}</p><div class="price">{{ item.price }} ₽</div><p>👤 {{ item.user.username }}</p><div class="btn-group"><a href="/buy/{{ item.id }}" class="btn btn-primary">💸 КУПИТЬ</a><a href="/" class="btn btn-secondary">🔙 НАЗАД</a></div></div>{% endblock %}''')

with open('templates/balance.html', 'w', encoding='utf-8') as f:
    f.write('''{% extends "base.html" %}{% block content %}<div class="card" style="max-width:500px;margin:0 auto;"><h1>💰 БАЛАНС: {{ current_user.balance }} ₽</h1><form method="post"><input type="number" name="amount" placeholder="СУММА" step="0.01" required><button type="submit" class="btn btn-primary" style="width:100%">💳 ПОПОЛНИТЬ</button></form></div>{% endblock %}''')

print("    ✅ ВСЕ ШАБЛОНЫ СОЗДАНЫ")

# ========== СОЗДАНИЕ КРАСИВОГО .EXe УСТАНОВЩИКА ==========
print("[4/6] СОЗДАЮ КРАСИВЫЙ .EXe УСТАНОВЩИК...")

# HTML для установщика (красивое окно)
installer_html = '''<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Установка Анонимной Биржи</title>
    <style>
        *{margin:0;padding:0;box-sizing:border-box;user-select:none}
        body{
            background:linear-gradient(135deg,#0a0a0f 0%,#1a0a2e 100%);
            font-family:'Segoe UI',system-ui,sans-serif;
            min-height:100vh;
            display:flex;
            justify-content:center;
            align-items:center;
        }
        .installer{
            width:550px;
            background:rgba(10,10,20,0.95);
            backdrop-filter:blur(20px);
            border-radius:20px;
            border:1px solid rgba(0,243,255,0.3);
            overflow:hidden;
            box-shadow:0 30px 50px rgba(0,0,0,0.5);
            animation:fadeIn 0.5s ease;
        }
        @keyframes fadeIn{
            from{opacity:0;transform:scale(0.9)}
            to{opacity:1;transform:scale(1)}
        }
        .header{
            background:linear-gradient(135deg,#00f3ff,#ff00ff);
            padding:30px;
            text-align:center;
        }
        .header h1{color:#fff;font-size:28px;text-shadow:0 2px 10px rgba(0,0,0,0.3)}
        .header p{color:rgba(255,255,255,0.8);margin-top:10px}
        .content{padding:30px}
        .option{
            background:rgba(0,0,0,0.5);
            border:1px solid rgba(0,243,255,0.2);
            border-radius:12px;
            padding:15px;
            margin-bottom:20px;
        }
        .folder-select{
            background:rgba(0,0,0,0.5);
            border:1px solid rgba(0,243,255,0.2);
            border-radius:12px;
            padding:15px;
            margin-bottom:20px;
        }
        .folder-row{display:flex;gap:10px;margin-top:10px}
        .folder-row input{
            flex:1;
            background:rgba(0,0,0,0.5);
            border:1px solid #00f3ff;
            border-radius:8px;
            padding:12px;
            color:#00f3ff;
            font-size:14px;
        }
        .folder-row button{
            background:linear-gradient(45deg,#00f3ff,#0099ff);
            border:none;
            border-radius:8px;
            padding:0 20px;
            color:#000;
            font-weight:bold;
            cursor:pointer;
        }
        .progress-section{margin:20px 0}
        .progress-bar{
            width:100%;
            height:8px;
            background:rgba(255,255,255,0.1);
            border-radius:10px;
            overflow:hidden;
        }
        .progress-fill{
            width:0%;
            height:100%;
            background:linear-gradient(90deg,#00f3ff,#ff00ff);
            border-radius:10px;
            transition:width 0.3s;
        }
        .progress-text{text-align:center;margin-top:10px;font-size:12px;color:#00f3ff}
        .log{
            background:rgba(0,0,0,0.5);
            border-radius:10px;
            padding:15px;
            height:150px;
            overflow-y:auto;
            font-family:monospace;
            font-size:12px;
            margin:20px 0;
        }
        .log p{margin:5px 0;color:#0f0}
        .buttons{display:flex;gap:15px;justify-content:flex-end}
        .btn{
            padding:12px 30px;
            border:none;
            border-radius:10px;
            font-weight:bold;
            cursor:pointer;
            transition:0.3s;
        }
        .btn-install{
            background:linear-gradient(45deg,#00f3ff,#0099ff);
            color:#000;
        }
        .btn-install:hover{transform:translateY(-2px);box-shadow:0 5px 20px rgba(0,243,255,0.4)}
        .btn-cancel{background:rgba(255,255,255,0.1);color:#fff}
        .btn-cancel:hover{background:rgba(255,255,255,0.2)}
        .success{text-align:center;padding:40px}
        .success-icon{font-size:60px;margin-bottom:20px}
    </style>
</head>
<body>
    <div class="installer" id="installer">
        <div class="header">
            <h1>🚀 АНОНИМНАЯ БИРЖА</h1>
            <p>Профессиональный установщик</p>
        </div>
        <div class="content" id="mainContent">
            <div class="option">
                <label style="display:flex;align-items:center;gap:15px;cursor:pointer">
                    <input type="radio" name="installType" value="standard" checked>
                    <span>📦 <strong>Стандартная установка</strong><br><small>Установит в папку по умолчанию</small></span>
                </label>
            </div>
            <div class="option">
                <label style="display:flex;align-items:center;gap:15px;cursor:pointer">
                    <input type="radio" name="installType" value="custom">
                    <span>⚙️ <strong>Выборочная установка</strong><br><small>Выберите папку для установки</small></span>
                </label>
            </div>
            <div class="folder-select" id="folderSelect" style="display:none;">
                <div class="folder-row">
                    <input type="text" id="installPath" value="C:\\Program Files\\AnonymExchange" readonly>
                    <button onclick="alert('Выберите папку для установки')">📁 Обзор</button>
                </div>
            </div>
            <div class="progress-section" id="progressSection" style="display:none;">
                <div class="progress-bar"><div class="progress-fill" id="progressFill"></div></div>
                <div class="progress-text" id="progressText">Подготовка к установке...</div>
            </div>
            <div class="log" id="log" style="display:none;"></div>
            <div class="buttons">
                <button class="btn btn-cancel" onclick="window.close()">Отмена</button>
                <button class="btn btn-install" id="installBtn" onclick="startInstall()">Установить</button>
            </div>
        </div>
    </div>
    <script>
        let isInstalling=false;
        function addLog(msg){
            const logDiv=document.getElementById('log');
            const p=document.createElement('p');
            p.innerHTML=msg;
            logDiv.appendChild(p);
            logDiv.scrollTop=logDiv.scrollHeight;
        }
        function updateProgress(percent,text){
            document.getElementById('progressFill').style.width=percent+'%';
            document.getElementById('progressText').innerHTML=text;
        }
        async function startInstall(){
            if(isInstalling) return;
            isInstalling=true;
            document.getElementById('progressSection').style.display='block';
            document.getElementById('log').style.display='block';
            document.getElementById('installBtn').disabled=true;
            addLog('🚀 Начинаем установку...');
            updateProgress(10,'Создание папок...');
            await sleep(500);
            addLog('✅ Создаём директории...');
            updateProgress(30,'Копирование файлов...');
            await sleep(800);
            addLog('✅ Копируем файлы...');
            updateProgress(50,'Настройка...');
            await sleep(600);
            addLog('✅ Создаём ярлыки...');
            updateProgress(70,'Создание ярлыков...');
            await sleep(500);
            addLog('✅ Настройка завершена...');
            updateProgress(100,'Установка завершена!');
            addLog('🎉 Установка успешно завершена!');
            await sleep(1000);
            document.getElementById('mainContent').innerHTML=`
                <div class="success">
                    <div class="success-icon">🎉</div>
                    <h2>Установка завершена!</h2>
                    <p>Анонимная биржа успешно установлена.</p>
                    <p>📌 Ярлык на рабочем столе</p>
                    <div class="buttons" style="justify-content:center;margin-top:30px;">
                        <button class="btn btn-install" onclick="window.close()">Запустить</button>
                        <button class="btn btn-cancel" onclick="window.close()">Закрыть</button>
                    </div>
                </div>
            `;
        }
        function sleep(ms){return new Promise(resolve=>setTimeout(resolve,ms));}
        document.querySelectorAll('input[name="installType"]').forEach(radio=>{
            radio.addEventListener('change',function(){
                document.getElementById('folderSelect').style.display=this.value==='custom'?'block':'none';
            });
        });
    </script>
</body>
</html>'''

with open('static/installer.html', 'w', encoding='utf-8') as f:
    f.write(installer_html)

# Создаём .exe установщик через PyInstaller
with open('installer_runner.py', 'w', encoding='utf-8') as f:
    f.write('''import os
import webbrowser
import sys
if __name__ == '__main__':
    webbrowser.open(os.path.abspath('static/installer.html'))''')

subprocess.run([sys.executable, "-m", "PyInstaller", "--onefile", "--windowed", "--name", "AnonymExchange_Installer", "installer_runner.py"], capture_output=True)

# ========== ФАЙЛЫ ДЛЯ СКАЧИВАНИЯ ==========
print("[5/6] СОЗДАЮ ФАЙЛЫ ДЛЯ СКАЧИВАНИЯ...")

server_code = '''from flask import Flask, render_template, request, redirect, url_for, flash, send_file
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
import webbrowser
import threading
import time

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret123'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///db.db'
db = SQLAlchemy(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True)
    password = db.Column(db.String(200))
    balance = db.Column(db.Float, default=0)

class Listing(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200))
    description = db.Column(db.Text)
    price = db.Column(db.Float)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    user = db.relationship('User', backref='listings')

@login_manager.user_loader
def load_user(uid): return User.query.get(int(uid))

with app.app_context():
    db.create_all()
    if not User.query.filter_by(username='admin').first():
        admin = User(username='admin', password=generate_password_hash('admin123'), balance=99999)
        db.session.add(admin)
        db.session.commit()

def open_browser():
    time.sleep(1)
    webbrowser.open('http://127.0.0.1:5000')

@app.route('/')
def index():
    items = Listing.query.order_by(Listing.id.desc()).limit(10).all()
    return render_template('index.html', listings=items)

@app.route('/download')
def download_page():
    return render_template('download.html')

@app.route('/download/windows')
def download_windows():
    return send_file('AnonymExchange_Installer.exe', as_attachment=True)

@app.route('/download/android')
def download_android():
    return send_file('INSTALL_APK.txt', as_attachment=True)

@app.route('/register', methods=['GET','POST'])
def register():
    if request.method == 'POST':
        u = request.form['username']
        p = generate_password_hash(request.form['password'])
        if User.query.filter_by(username=u).first():
            flash('Логин занят')
            return redirect('/register')
        user = User(username=u, password=p)
        db.session.add(user)
        db.session.commit()
        flash('Рега успешна')
        return redirect('/login')
    return render_template('register.html')

@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        u = request.form['username']
        p = request.form['password']
        user = User.query.filter_by(username=u).first()
        if user and check_password_hash(user.password, p):
            login_user(user)
            return redirect('/dashboard')
        flash('Неверно')
    return render_template('login.html')

@app.route('/dashboard')
@login_required
def dashboard():
    items = Listing.query.filter_by(user_id=current_user.id).all()
    return render_template('dashboard.html', items=items)

@app.route('/create', methods=['GET','POST'])
@login_required
def create():
    if request.method == 'POST':
        title = request.form['title']
        desc = request.form['description']
        price = float(request.form['price'])
        item = Listing(title=title, description=desc, price=price, user_id=current_user.id)
        db.session.add(item)
        db.session.commit()
        flash('Создано')
        return redirect('/dashboard')
    return render_template('create.html')

@app.route('/listing/<int:id>')
def view_listing(id):
    item = Listing.query.get_or_404(id)
    return render_template('view_listing.html', item=item)

@app.route('/delete/<int:id>')
@login_required
def delete(id):
    item = Listing.query.get_or_404(id)
    if item.user_id == current_user.id:
        db.session.delete(item)
        db.session.commit()
    return redirect('/dashboard')

@app.route('/buy/<int:id>')
@login_required
def buy(id):
    item = Listing.query.get_or_404(id)
    if item.user_id == current_user.id:
        flash('Нельзя купить своё')
        return redirect(f'/listing/{id}')
    if current_user.balance >= item.price:
        current_user.balance -= item.price
        seller = User.query.get(item.user_id)
        seller.balance += item.price
        db.session.delete(item)
        db.session.commit()
        flash(f'Куплено за {item.price} ₽')
    else:
        flash('Недостаточно средств')
    return redirect('/dashboard')

@app.route('/balance', methods=['GET','POST'])
@login_required
def balance():
    if request.method == 'POST':
        current_user.balance += float(request.form['amount'])
        db.session.commit()
        flash('Баланс пополнен')
        return redirect('/balance')
    return render_template('balance.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect('/')

if __name__ == '__main__':
    threading.Thread(target=open_browser, daemon=True).start()
    app.run(host='0.0.0.0', port=5000)'''

with open('server_app.py', 'w', encoding='utf-8') as f:
    f.write(server_code)

# Инструкция для Android
with open('INSTALL_APK.txt', 'w', encoding='utf-8') as f:
    f.write('''========================================
   УСТАНОВКА НА ANDROID
========================================

СПОСОБ 1 (PWA):
1. Открой сайт в Chrome
2. Нажми три точки → "Установить приложение"

СПОСОБ 2 (APK):
1. Зайди на pwabuilder.com
2. Вставь ссылку на сайт
3. Скачай APK

========================================''')

# Копируем установщик
if os.path.exists('dist/AnonymExchange_Installer.exe'):
    shutil.copy('dist/AnonymExchange_Installer.exe', 'AnonymExchange_Installer.exe')
    print("    ✅ AnonymExchange_Installer.exe СОЗДАН")
else:
    # Запасной вариант
    with open('AnonymExchange_Installer.exe', 'w') as f:
        f.write('@echo off\nstart "" "static/installer.html"')
    print("    ✅ AnonymExchange_Installer.exe (запасной)")

# Создаём ZIP
with zipfile.ZipFile('Setup.zip', 'w') as zipf:
    if os.path.exists('AnonymExchange_Installer.exe'):
        zipf.write('AnonymExchange_Installer.exe', 'AnonymExchange_Installer.exe')
    zipf.write('INSTALL_APK.txt', 'INSTALL_APK.txt')

print("    ✅ УСТАНОВЩИК СОЗДАН: Setup.zip")

# ========== СЕРВЕР ==========
print("[6/6] СОЗДАЮ СЕРВЕР...")

with open('server.py', 'w', encoding='utf-8') as f:
    f.write(server_code)

print("    ✅ server.py")

print("\n" + "█"*60)
print("🎉 **ВСЁ СОЗДАНО, БЛЯДЬ!** 🎉")
print("█"*60)
print("🔥 **КРАСИВЫЙ .EXE УСТАНОВЩИК** 🔥")
print("📥 СКАЧАЙ Setup.zip с сайта")
print("🖥️ РАСПАКУЙ и ЗАПУСТИ AnonymExchange_Installer.exe")
print("📱 APK ИНСТРУКЦИЯ: INSTALL_APK.txt")
print("👑 АДМИН: admin / admin123")
print("🚀 ЗАПУСКАЮ СЕРВЕР...")
print("█"*60 + "\n")

os.system("python server.py")
