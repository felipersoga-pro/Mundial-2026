import os
from flask import Flask, render_template, request, redirect, url_for, flash
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from models import db, User, Sticker, StickerRepetida
from sqlalchemy import event
from sqlalchemy.engine import Engine

app = Flask(__name__)
app.config['SECRET_KEY'] = 'mundial_2026_super_secret'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///mundial.db?timeout=15'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

@event.listens_for(Engine, "connect")
def set_sqlite_pragma(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA journal_mode=WAL")
    cursor.execute("PRAGMA synchronous=NORMAL")
    cursor.close()

db.init_app(app)

login_manager = LoginManager()
login_manager.login_view = 'login'
login_manager.init_app(app)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@app.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user = User.query.filter_by(username=username).first()
        if user and user.check_password(password):
            login_user(user, remember=True)
            return redirect(url_for('dashboard'))
        else:
            flash('Usuario o contraseña incorrectos', 'error')
            
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
        
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user = User.query.filter_by(username=username).first()
        if user:
            flash('El nombre de usuario ya existe', 'error')
            return redirect(url_for('register'))
            
        new_user = User(username=username)
        new_user.set_password(password)
        
        db.session.add(new_user)
        db.session.commit()
        
        flash('Registro exitoso. ¡Inicia sesión!', 'success')
        return redirect(url_for('login'))
        
    return render_template('register.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))

@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html')


equipos_data = [
    {"id": "carta-00", "name": "Carta 00", "flag": "✨", "count": 1},
    {"id": "fwc", "name": "FWC", "flag": "🏆", "count": 19},
    {"id": "mexico", "name": "Mexico", "flag": "MEX", "count": 20},
    {"id": "south-africa", "name": "South Africa", "flag": "RSA", "count": 20},
    {"id": "korea-republic", "name": "Korea Republic", "flag": "KOR", "count": 20},
    {"id": "czechia", "name": "Czechia", "flag": "CZE", "count": 20},
    {"id": "brazil", "name": "Brazil", "flag": "BRA", "count": 20},
    {"id": "morocco", "name": "Morocco", "flag": "MAR", "count": 20},
    {"id": "haiti", "name": "Haiti", "flag": "HTI", "count": 20},
    {"id": "scotland", "name": "Scotland", "flag": "SCO", "count": 20},
    {"id": "germany", "name": "Germany", "flag": "GER", "count": 20},
    {"id": "curacao", "name": "Curacao", "flag": "CUW", "count": 20},
    {"id": "cote-divoire", "name": "Cote d'Ivoire", "flag": "CIV", "count": 20},
    {"id": "ecuador", "name": "Ecuador", "flag": "ECU", "count": 20},
    {"id": "belgium", "name": "Belgium", "flag": "BEL", "count": 20},
    {"id": "egipt", "name": "Egipt", "flag": "EGY", "count": 20},
    {"id": "ir-iran", "name": "IR Iran", "flag": "IRN", "count": 20},
    {"id": "new-zealand", "name": "New Zealand", "flag": "NZL", "count": 20},
    {"id": "france", "name": "France", "flag": "FRA", "count": 20},
    {"id": "senegal", "name": "Senegal", "flag": "SEN", "count": 20},
    {"id": "iraq", "name": "Iraq", "flag": "IRQ", "count": 20},
    {"id": "norway", "name": "Norway", "flag": "NOR", "count": 20},
    {"id": "portugal", "name": "Portugal", "flag": "POR", "count": 20},
    {"id": "congo-dr", "name": "Congo DR", "flag": "COD", "count": 20},
    {"id": "uzbekistan", "name": "Uzbekistan", "flag": "IZB", "count": 20},
    {"id": "colombia", "name": "Colombia", "flag": "COL", "count": 20},
    {"id": "canada", "name": "Canada", "flag": "CAN", "count": 20},
    {"id": "bosnia", "name": "Bosnia-Herzegovina", "flag": "BIH", "count": 20},
    {"id": "qatar", "name": "Qatar", "flag": "QAT", "count": 20},
    {"id": "switzerland", "name": "Switzerland", "flag": "SUI", "count": 20},
    {"id": "usa", "name": "USA", "flag": "USA", "count": 20},
    {"id": "paraguay", "name": "Paraguay", "flag": "PAR", "count": 20},
    {"id": "australia", "name": "Australia", "flag": "AUS", "count": 20},
    {"id": "turkiye", "name": "Turkiye", "flag": "TUR", "count": 20},
    {"id": "netherlands", "name": "Netherlands", "flag": "NED", "count": 20},
    {"id": "japan", "name": "Japan", "flag": "JPN", "count": 20},
    {"id": "sweden", "name": "Sweden", "flag": "SWE", "count": 20},
    {"id": "tunisia", "name": "Tunisia", "flag": "TUN", "count": 20},
    {"id": "spain", "name": "Spain", "flag": "ESP", "count": 20},
    {"id": "cabo-verde", "name": "Cabo verde", "flag": "CPV", "count": 20},
    {"id": "saudi-arabia", "name": "Saudi Arabia", "flag": "KSA", "count": 20},
    {"id": "uruguay", "name": "Uruguay", "flag": "URU", "count": 20},
    {"id": "argentina", "name": "Argentina", "flag": "ARG", "count": 20},
    {"id": "algeria", "name": "Algeria", "flag": "ALG", "count": 20},
    {"id": "austria", "name": "Austria", "flag": "AUT", "count": 20},
    {"id": "jordan", "name": "Jordan", "flag": "JOR", "count": 20},
    {"id": "england", "name": "England", "flag": "ENG", "count": 20},
    {"id": "croatia", "name": "Croatia", "flag": "CRO", "count": 20},
    {"id": "ghana", "name": "Ghana", "flag": "GHA", "count": 20},
    {"id": "panama", "name": "Panama", "flag": "PAN", "count": 20},
    {"id": "cc", "name": "Coca Cola", "flag": "🥤", "count": 14}
]

@app.route('/selecciones')
@login_required
def selecciones():
    return render_template('selecciones.html', equipos=equipos_data)

@app.route('/equipo/<equipo_id>', methods=['GET', 'POST'])
@login_required
def equipo(equipo_id):
    equipo = next((e for e in equipos_data if e['id'] == equipo_id), None)
    if not equipo:
        flash('Selección no encontrada', 'error')
        return redirect(url_for('selecciones'))
        
    if request.method == 'POST':
        marcadas = request.form.getlist('monas')
        marcadas_ints = [int(m) for m in marcadas if m.isdigit()]
        
        Sticker.query.filter_by(user_id=current_user.id, equipo_id=equipo_id).delete()
        
        for num in marcadas_ints:
            if 1 <= num <= equipo['count']:
                nuevo_sticker = Sticker(user_id=current_user.id, equipo_id=equipo_id, numero=num)
                db.session.add(nuevo_sticker)
        
        db.session.commit()
        flash('Monas guardadas exitosamente', 'success')
        return redirect(url_for('equipo', equipo_id=equipo_id))
        
    stickers_db = Sticker.query.filter_by(user_id=current_user.id, equipo_id=equipo_id).all()
    marcadas = [s.numero for s in stickers_db]
    
    return render_template('equipo.html', equipo=equipo, marcadas=marcadas)

@app.route('/repetidas')
@login_required
def repetidas():
    return render_template('repetidas.html', equipos=equipos_data)

@app.route('/equipo_repetida/<equipo_id>', methods=['GET', 'POST'])
@login_required
def equipo_repetida(equipo_id):
    equipo = next((e for e in equipos_data if e['id'] == equipo_id), None)
    if not equipo:
        flash('Selección no encontrada', 'error')
        return redirect(url_for('repetidas'))
        
    if request.method == 'POST':
        stickers_db = StickerRepetida.query.filter_by(user_id=current_user.id, equipo_id=equipo_id).all()
        stickers_map = {s.numero: s for s in stickers_db}
        
        for i in range(1, equipo['count'] + 1):
            cantidad_str = request.form.get(f'cantidad_{i}')
            if cantidad_str is not None:
                try:
                    cantidad = int(cantidad_str)
                    if 0 <= cantidad <= 100:
                        sticker_rep = stickers_map.get(i)
                        if sticker_rep:
                            if cantidad == 0:
                                db.session.delete(sticker_rep)
                            elif sticker_rep.cantidad != cantidad:
                                sticker_rep.cantidad = cantidad
                        else:
                            if cantidad > 0:
                                nuevo_rep = StickerRepetida(user_id=current_user.id, equipo_id=equipo_id, numero=i, cantidad=cantidad)
                                db.session.add(nuevo_rep)
                except ValueError:
                    pass
        
        db.session.commit()
        flash('Monas repetidas guardadas exitosamente', 'success')
        return redirect(url_for('equipo_repetida', equipo_id=equipo_id))
        
    stickers_db = StickerRepetida.query.filter_by(user_id=current_user.id, equipo_id=equipo_id).all()
    cantidades = {s.numero: s.cantidad for s in stickers_db}
    
    return render_template('equipo_repetida.html', equipo=equipo, cantidades=cantidades)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    from waitress import serve
    serve(app, host='0.0.0.0', port=5000, threads=6)