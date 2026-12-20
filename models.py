from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Machine(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    machine_name = db.Column(db.String(100), nullable=False)
    machine_model = db.Column(db.String(100))
    department = db.Column(db.String(100))
    installation_date = db.Column(db.String(30))
    status = db.Column(db.String(30), default="Active")