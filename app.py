import os
import click
from flask import Flask, Blueprint, render_template
from config import Config
from extensions import db, login_manager
from models import User
from routes.auth import auth_bp
from routes.student import student_bp

main_bp = Blueprint("main", __name__)

@main_bp.route("/")
def index():
    return render_template("index.html")

# --- FIX: Not Found varathirikan ---
# Frontend tab click cheyyumbol ee URL ilottu pokum,
# athu kondu ellathinum index.html thanne kodukkanam
@main_bp.route("/resume-match")
@main_bp.route("/my-interviews")
@main_bp.route("/study-materials")
@main_bp.route("/mock-interview")
@main_bp.route("/dashboard")
def spa_pages():
    return render_template("index.html")

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

    db.init_app(app)
    login_manager.init_app(app)

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(student_bp)

    with app.app_context():
        db.create_all()

    @app.cli.command("seed-admin")
    def seed_admin():
        user = User.query.filter_by(email="admin@example.com").first()
        if not user:
            u = User(email="admin@example.com", role="admin")
            u.set_password("admin123")
            db.session.add(u)
            db.session.commit()
            click.echo("Admin created: admin@example.com / admin123")
        else:
            click.echo("Admin already exists.")

    return app

app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
