
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, User, Announcement
from auth import make_password_hash
from config import Config

engine = create_engine(Config.SQLALCHEMY_DATABASE_URI)
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)
s = Session()
if not s.query(User).filter_by(username='admin').first():
    s.add(User(username='admin', password_hash=make_password_hash('admin123'), role='admin'))
if not s.query(Announcement).first():
    s.add(Announcement(title='Welcome to CSIR Pensioners Portal', body='This is a seeded announcement.'))
s.commit()
print('Database initialized & seeded.')
