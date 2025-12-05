
import os
from flask import Blueprint, request, jsonify, send_from_directory
from models import FileAsset, User
from auth import jwt_required
from config import Config

bp = Blueprint('files', __name__, url_prefix='/api/files')
CATEGORY_DIR = { 'public':'public','employee':'employees','pensioner':'pensioners','life_certificate':'life_certificates' }

def storage_path(category):
    return os.path.join(Config.STORAGE_ROOT, CATEGORY_DIR.get(category, 'public'))

def get_session():
    from app import SessionLocal
    return SessionLocal()

@bp.post('/upload')
@jwt_required(roles=['admin','employee','pensioner'])
def upload_file():
    category = request.form.get('category','public'); file = request.files.get('file')
    if not file: return jsonify({'error':'No file'}), 400
    dest_dir = storage_path(category); os.makedirs(dest_dir, exist_ok=True)
    fullpath = os.path.join(dest_dir, file.filename); file.save(fullpath)
    s = get_session(); uploader = s.query(User).filter_by(username=request.jwt_claims['sub']).first()
    asset = FileAsset(filename=file.filename, original_name=file.filename, size_bytes=os.path.getsize(fullpath), category=category, uploaded_by=uploader.id if uploader else None)
    s.add(asset); s.commit(); return jsonify({'id':asset.id, 'path':f'/api/files/download/{category}/{file.filename}'}), 201

@bp.get('/list/<category>')
def list_files(category):
    s = get_session(); rows = s.query(FileAsset).filter_by(category=category).order_by(FileAsset.uploaded_at.desc()).all()
    return jsonify([{ 'id':f.id, 'original_name':f.original_name, 'filename':f.filename, 'size_bytes':f.size_bytes, 'uploaded_at':f.uploaded_at.isoformat() } for f in rows])

@bp.get('/download/<category>/<path:filename>')
def download(category, filename):
    return send_from_directory(storage_path(category), filename, as_attachment=True)
