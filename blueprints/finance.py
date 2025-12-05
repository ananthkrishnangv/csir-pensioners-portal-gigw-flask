
import os
import pandas as pd
from flask import Blueprint, request, jsonify
from models import Disbursement
from auth import jwt_required

bp = Blueprint('finance', __name__, url_prefix='/api/finance')

def get_session():
    from app import SessionLocal
    return SessionLocal()

@bp.post('/upload-excel')
@jwt_required(roles=['admin'])
def upload_excel():
    file = request.files.get('file')
    if not file: return jsonify({'error':'No file'}), 400
    tmp_root = 'storage'; os.makedirs(tmp_root, exist_ok=True)
    tmp = os.path.join(tmp_root, 'tmp_finance.xlsx'); file.save(tmp)
    df = pd.read_excel(tmp, engine='openpyxl')
    if not {'Date','Amount'}.issubset(set(df.columns)):
        return jsonify({'error':'Expected columns: Date, Amount'}), 400
    df['Date'] = pd.to_datetime(df['Date'], errors='coerce'); df = df.dropna(subset=['Date'])
    df['Year'] = df['Date'].dt.year; df['Month'] = df['Date'].dt.month
    agg = df.groupby(['Year','Month'])['Amount'].sum().reset_index()
    s = get_session()
    for _, row in agg.iterrows():
        s.add(Disbursement(year=int(row['Year']), month=int(row['Month']), amount=float(row['Amount']), source_file=os.path.basename(tmp)))
    s.commit(); return jsonify({'inserted': len(agg)})

@bp.get('/monthly')
def monthly_totals():
    s = get_session(); rows = s.query(Disbursement).order_by(Disbursement.year, Disbursement.month).all()
    return jsonify([{ 'year':d.year, 'month':d.month, 'amount':d.amount } for d in rows])
