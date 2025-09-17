from . import db
from datetime import datetime

class Location(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    street = db.Column(db.String(200))
    city = db.Column(db.String(100))
    state = db.Column(db.String(50))
    zip = db.Column(db.String(20))
    ownership_group = db.Column(db.String(100))
    date_of_collection = db.Column(db.Date)
    sections = db.relationship('Section', backref='location', lazy=True)

class Section(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    location_id = db.Column(db.Integer, db.ForeignKey('location.id'), nullable=False)
    entries = db.relationship('Entry', backref='section', lazy=True)

class Entry(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    section_id = db.Column(db.Integer, db.ForeignKey('section.id'), nullable=False)
    data = db.Column(db.JSON)  # Store entry fields as JSON for flexibility
    photo = db.Column(db.LargeBinary)  # Store photo as binary (can be changed to file path)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
