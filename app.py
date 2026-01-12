from flask import Flask, request, jsonify
import os

from config import UPLOAD_FOLDER, DATABASE_URL
from parser.extract_text import extract_text
from parser.nlp_parser import parse_resume

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from database.models import Base, Candidate

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Database setup
engine = create_engine(DATABASE_URL)
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)

# Create uploads folder
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/upload", methods=["POST"])
def upload_resume():
    if "resume" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["resume"]
    file_path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(file_path)

    text = extract_text(file_path)
    parsed_data = parse_resume(text)

    session = Session()
    candidate = Candidate(
        name=parsed_data["name"],
        email=parsed_data["email"],
        skills=",".join(parsed_data.get("skills") or []),
        education=parsed_data["education"]
    )
    session.add(candidate)
    session.commit()
    session.close()

    return jsonify(parsed_data)

@app.route("/candidates", methods=["GET"])
def get_candidates():
    session = Session()
    candidates = session.query(Candidate).all()
    session.close()

    return jsonify([
        {
            "name": c.name,
            "email": c.email,
            "skills": c.skills.split(",") if c.skills else [],
            "education": c.education
        }
        for c in candidates
    ])

if __name__ == "__main__":
    app.run(debug=True)
