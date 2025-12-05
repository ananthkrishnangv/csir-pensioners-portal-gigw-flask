
from flask import Blueprint, request, jsonify
from models import Pensioner
from auth import jwt_required

bp = Blueprint('pensioners', __name__, url_prefix='/api/pensioners')

def get_session():
    from app import SessionLocal
    return SessionLocal()

@bp.get('/')
def list_pensioners():
    s = get_session(); rows = s.query(Pensioner).order_by(Pensioner.name).all()
    return jsonify([{ 'id':p.id, 'name':p.name, 'emp_no':p.emp_no, 'status':p.status, 'contact':p.contact } for p in rows])

@bp.post('/')
@jwt_required(roles=['admin'])
def create_pensioner():
    data = request.json or {}; s = get_session()
    p = Pensioner(name=data['name'], emp_no=data['emp_no'], status=data.get('status','Active'), contact=data.get('contact',''))
    s.add(p); s.commit(); return jsonify({'id':p.id}), 201

@bp.put('/<int:pid>')
@jwt_required(roles=['admin'])
def update_pensioner(pid):
    s = get_session(); p = s.query(Pensioner).get(pid)
    if not p: return jsonify({'error':'Not found'}), 404
    data = request.json or {}
    p.name = data.get('name', p.name); p.emp_no = data.get('emp_no', p.emp_no); p.status = data.get('status', p.status); p.contact = data.get('contact', p.contact)
    s.commit(); return jsonify({'ok': True})
