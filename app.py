
from flask import Flask, render_template, request, jsonify, redirect, url_for, make_response
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from config import Config
from models import Base, User
from auth import issue_token, verify_password
from i18n_util import inject_i18n

engine = create_engine(Config.SQLALCHEMY_DATABASE_URI)
SessionLocal = sessionmaker(bind=engine)
Base.metadata.create_all(engine)

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    inject_i18n(app)

    from blueprints.announcements import bp as announcements_bp
    from blueprints.files import bp as files_bp
    from blueprints.pensioners import bp as pensioners_bp
    from blueprints.finance import bp as finance_bp
    app.register_blueprint(announcements_bp)
    app.register_blueprint(files_bp)
    app.register_blueprint(pensioners_bp)
    app.register_blueprint(finance_bp)

    @app.get("/")
    def home():
        return render_template("index.html", last_updated="2025-12-05")

    @app.get("/downloads")
    def downloads():
        return render_template("downloads.html", last_updated="2025-12-05")

    @app.get("/dashboard")
    def dashboard():
        return render_template("dashboard.html", last_updated="2025-12-05")

    @app.get("/sitemap")
    def sitemap():
        return render_template("sitemap.html", last_updated="2025-12-05")

    @app.get("/accessibility")
    def accessibility():
        return render_template("accessibility.html", last_updated="2025-12-05")

    @app.get("/help")
    def help_page():
        return render_template("help.html", last_updated="2025-12-05")

    @app.get("/policy/logo")
    def logo_policy():
        return render_template("policy_logo.html", last_updated="2025-12-05")

    @app.get("/contact")
    def contact():
        return render_template("contact.html", last_updated="2025-12-05")

    @app.get("/feedback")
    def feedback():
        return render_template("feedback.html", last_updated="2025-12-05")

    @app.get("/lang/<code>")
    def set_lang(code):
        if code not in Config.SUPPORTED_LANGS:
            code = Config.DEFAULT_LANG
        resp = make_response(redirect(request.referrer or url_for('home')))
        resp.set_cookie('lang', code, max_age=60*60*24*365)
        return resp

    @app.post("/api/login")
    def login():
        s = SessionLocal()
        data = request.json or {}
        u = s.query(User).filter_by(username=data.get("username")).first()
        if not u or not verify_password(data.get("password",""), u.password_hash):
            return jsonify({"error":"Invalid credentials"}), 401
        return jsonify({"token": issue_token(u), "role": u.role})

    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
