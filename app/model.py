from app import db


class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)  # lowercase primary_key
    title = db.Column(db.String(10), nullable=False)  # lowercase nullable
    status = db.Column(db.String(10), default="Pending")
