
from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os
app = Flask(__name__)
db_path = os.path.join(os.path.dirname(__file__), "events.db")
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///" + db_path
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

class College(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)

class Event(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    college_id = db.Column(db.Integer, db.ForeignKey('college.id'), nullable=False)
    title = db.Column(db.String, nullable=False)
    event_type = db.Column(db.String, nullable=False)
    start_date = db.Column(db.String)
    end_date = db.Column(db.String)
    capacity = db.Column(db.Integer, default=0)
    cancelled = db.Column(db.Boolean, default=False)

class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    college_id = db.Column(db.Integer, db.ForeignKey('college.id'), nullable=False)
    name = db.Column(db.String, nullable=False)
    roll = db.Column(db.String, nullable=True)

class Registration(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    event_id = db.Column(db.Integer, db.ForeignKey('event.id'), nullable=False)
    student_id = db.Column(db.Integer, db.ForeignKey('student.id'), nullable=False)
    registered_at = db.Column(db.String, default=lambda: datetime.utcnow().isoformat())
    __table_args__ = (db.UniqueConstraint('event_id', 'student_id', name='_event_student_uc'),)

class Attendance(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    event_id = db.Column(db.Integer, db.ForeignKey('event.id'), nullable=False)
    student_id = db.Column(db.Integer, db.ForeignKey('student.id'), nullable=False)
    present = db.Column(db.Boolean, default=True)
    marked_at = db.Column(db.String, default=lambda: datetime.utcnow().isoformat())
    __table_args__ = (db.UniqueConstraint('event_id', 'student_id', name='_att_event_student_uc'),)

class Feedback(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    event_id = db.Column(db.Integer, db.ForeignKey('event.id'), nullable=False)
    student_id = db.Column(db.Integer, db.ForeignKey('student.id'), nullable=False)
    rating = db.Column(db.Integer, nullable=False)
    comment = db.Column(db.String, nullable=True)
    submitted_at = db.Column(db.String, default=lambda: datetime.utcnow().isoformat())
    __table_args__ = (db.UniqueConstraint('event_id', 'student_id', name='_fb_event_student_uc'),)

@app.route("/health")
def health():
    return jsonify({"status":"ok"})

# minimal endpoints
@app.route("/events", methods=["POST"])
def create_event():
    data = request.json
    ev = Event(college_id=data["college_id"], title=data["title"], event_type=data.get("event_type","workshop"),
               start_date=data.get("start_date"), end_date=data.get("end_date"), capacity=data.get("capacity",0))
    db.session.add(ev); db.session.commit()
    return jsonify({"id":ev.id}),201

@app.route("/students", methods=["POST"])
def create_student():
    data = request.json
    s = Student(college_id=data["college_id"], name=data["name"], roll=data.get("roll"))
    db.session.add(s); db.session.commit()
    return jsonify({"id":s.id}),201

@app.route("/events/<int:event_id>/register", methods=["POST"])
def register_student(event_id):
    data = request.json
    student_id = data["student_id"]
    reg = Registration(event_id=event_id, student_id=student_id)
    try:
        db.session.add(reg); db.session.commit()
    except Exception as e:
        db.session.rollback(); return jsonify({"error":"duplicate or invalid registration"}),400
    return jsonify({"id":reg.id}),201

@app.route("/events/<int:event_id>/attendance", methods=["POST"])
def mark_attendance(event_id):
    data = request.json
    student_id = data["student_id"]
    present = data.get("present", True)
    att = Attendance(event_id=event_id, student_id=student_id, present=present)
    try:
        db.session.add(att); db.session.commit()
    except Exception:
        db.session.rollback(); return jsonify({"error":"duplicate or invalid attendance"}),400
    return jsonify({"id":att.id}),201

@app.route("/events/<int:event_id>/feedback", methods=["POST"])
def submit_feedback(event_id):
    data = request.json
    student_id = data["student_id"]; rating = int(data["rating"])
    if rating<1 or rating>5: return jsonify({"error":"rating must be 1-5"}),400
    fb = Feedback(event_id=event_id, student_id=student_id, rating=rating, comment=data.get("comment"))
    try:
        db.session.add(fb); db.session.commit()
    except Exception:
        db.session.rollback(); return jsonify({"error":"duplicate or invalid feedback"}),400
    return jsonify({"id":fb.id}),201

if __name__ == "__main__":
    if not os.path.exists(os.path.join(os.path.dirname(__file__),"events.db")):
        db.create_all()
    app.run(host="0.0.0.0", port=5000, debug=True)
