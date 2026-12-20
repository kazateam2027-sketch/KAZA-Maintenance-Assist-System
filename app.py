
import os
from pathlib import Path

from flask import Flask, render_template
from models import db, Machine

app = Flask(__name__)

# Project Information
APP_ENV = os.getenv("APP_ENV", "development")

# Security Configuration
app.config["SECRET_KEY"] = os.getenv(
    "SECRET_KEY",
    "local-development-key-change-before-hosting"
)

if APP_ENV == "production" and not os.getenv("SECRET_KEY"):
    raise RuntimeError("SECRET_KEY environment variable is required!")

# Database Configuration
database_path = Path(
    os.getenv(
        "DATABASE_PATH",
        Path(app.root_path) / "database.db"
    )
).expanduser()

if not database_path.is_absolute():
    database_path = Path(app.root_path) / database_path

database_path.parent.mkdir(parents=True, exist_ok=True)

app.config["SQLALCHEMY_DATABASE_URI"] = (
    "sqlite:///" + database_path.as_posix()
)

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Initialize Database
db.init_app(app)

with app.app_context():
    db.create_all()


# Main Dashboard
@app.route("/")
def home():
    return render_template("dashboard.html")


# About Project
@app.route("/about")
def about():
    return {
        "project": "Maintenance Assist System",
        "team": "KAZA Team",
        "developer": "Abdul Jaleel",
        "college": "GCT Taxila",
        "department": "Mechatronics",
        "supervisor": "Sir Ehtisham",
        "email": "kaza.team2027@gmail.com"
    }


# Local Development Server
if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=int(os.getenv("PORT", 5000)),
        debug=APP_ENV != "production"
    )
