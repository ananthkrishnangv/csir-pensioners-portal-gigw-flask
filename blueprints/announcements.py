
from flask import Blueprint, request, jsonify
from models import Announcement
from auth import jwt_required

bp = Blueprint('announcements', __name__, url_prefix='/api/announcements')

def get_session():
    from app import SessionLocal
    return SessionLocal()

@bp.get('/')
def list_announcements():
    s = get_session()
    rows = s.query(Announcement).order_by(Announcement.published_at.desc()).all()
    return jsonify([{ 'id':a.id, 'title':a.title, 'body':a.body, 'published_at':a.published_at.isoformat(), 'is_published':a.is_published } for a in rows])

@bp.post('/')
@jwt_required(roles=['admin'])
def create_announcement():
    data = request.json or {}
    s = get_session(); a = Announcement(title=data['title'], body=data.get('body',''), is_published=data.get('is_published', True))
    s.add(a); s.commit(); return jsonify({'id': a.id}), 201

@bp.put('/<int:aid>')
@jwt_required(roles=['admin'])
def update_announcement(aid):
    s = get_session(); a = s.query(Announcement).get(aid)
    if not a: return jsonify({'error':'Not found'}), 404
    data = request.json or {}
    a.title = data.get('title', a.title); a.body = data.get('body', a.body); a.is_published = data.get('is_published', a.is_published)
    s.commit(); return jsonify({'ok': True})

@bp.delete('/<int:aid>')
@jwt_required(roles=['admin'])
def delete_announcement(aid):
    s = get_session(); a = s.query(Announcement).get(aid)
    if not a: return jsonify({'error':'Not found'}), 404
    s.delete(a); s.commit(); return jsonify({'ok': True})
