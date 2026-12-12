from flask import Blueprint, render_template, redirect, url_for, flash, request, abort
from flask_login import login_user, logout_user, login_required, current_user
from models import db, Usuario, Donacion, Solicitud
from forms import RegistroForm, LoginForm, DonacionForm

bp = Blueprint('main', __name__)

@bp.route('/')
def index():
    donaciones = Donacion.query.filter_by(estado='disponible').order_by(Donacion.fecha_vencimiento).all()
    return render_template('index.html', donaciones=donaciones)

@bp.route('/registro', methods=['GET','POST'])
def registro():
    form = RegistroForm()
    if form.validate_on_submit():
        if Usuario.query.filter_by(email=form.email.data).first():
            flash('El email ya está registrado.', 'danger')
            return redirect(url_for('main.registro'))
        u = Usuario(nombre=form.nombre.data, email=form.email.data, rol=form.rol.data)
        u.set_password(form.password.data)
        db.session.add(u); db.session.commit()
        flash('Registro exitoso. Inicia sesión.', 'success')
        return redirect(url_for('main.login'))
    return render_template('registro.html', form=form)

@bp.route('/login', methods=['GET','POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        u = Usuario.query.filter_by(email=form.email.data).first()
        if u and u.check_password(form.password.data):
            login_user(u)
            return redirect(url_for('main.index'))
        flash('Credenciales inválidas.', 'danger')
    return render_template('login.html', form=form)

@bp.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('main.index'))

@bp.route('/donaciones/nueva', methods=['GET','POST'])
@login_required
def nueva_donacion():
    if current_user.rol != 'comercio':
        abort(403)
    form = DonacionForm()
    if form.validate_on_submit():
        d = Donacion(comercio_id=current_user.id, producto=form.producto.data,
                     cantidad_kg=form.cantidad_kg.data, fecha_vencimiento=form.fecha_vencimiento.data)
        db.session.add(d); db.session.commit()
        flash('Donación publicada.', 'success')
        return redirect(url_for('main.index'))
    return render_template('donaciones.html', form=form)

@bp.route('/donaciones/<int:id>/solicitar', methods=['POST'])
@login_required
def solicitar(id):
    if current_user.rol != 'beneficiario':
        abort(403)
    d = Donacion.query.get_or_404(id)
    if d.estado != 'disponible':
        flash('Donación no disponible.', 'warning')
        return redirect(url_for('main.index'))
    s = Solicitud(donacion_id=d.id, beneficiario_id=current_user.id)
    d.estado = 'reservado'
    db.session.add(s); db.session.commit()
    flash('Solicitud enviada.', 'success')
    return redirect(url_for('main.index'))

@bp.route('/donaciones/<int:id>/eliminar', methods=['POST'])
@login_required
def eliminar_donacion(id):
    d = Donacion.query.get_or_404(id)
    if d.comercio_id != current_user.id and current_user.rol != 'admin':
        abort(403)
    db.session.delete(d); db.session.commit()
    flash('Donación eliminada.', 'info')
    return redirect(url_for('main.index'))