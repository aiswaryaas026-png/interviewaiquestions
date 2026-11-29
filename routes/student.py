from flask import Blueprint, render_template
from flask_login import login_required, current_user
from models import InterviewSession

student_bp = Blueprint("student", __name__)


@student_bp.route("/dashboard")
@login_required
def dashboard():
    sessions = (InterviewSession.query.filter_by(user_id=current_user.id)
                .order_by(InterviewSession.started_at.desc()).limit(5).all())
    scored = [s.overall_score for s in sessions if s.overall_score is not None]
    stats = {
        "total": InterviewSession.query.filter_by(user_id=current_user.id).count(),
        "avg": round(sum(scored) / len(scored), 1) if scored else 0,
    }
    return render_template("dashboard.html", sessions=sessions, stats=stats)
