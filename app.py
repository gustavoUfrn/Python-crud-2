from flask import Flask, render_template
from flask_scss import Scss
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime


app = Flask(__name__)
Scss(app)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
db = SQLAlchemy(app)

class myTasks(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.String, nullable=False)
    completed = db.Column(db.Integer, default=0)
    createdAt = db.Column(db.DateTime, default=datetime.utcnow)

    #dunder method of string representation
    def __repr__(self) -> str:
        return f'task {self.id}'
    
@app.route('/', methods=['POST', 'GET'])
def main():
    return render_template('index.html')

if __name__ == "__main__":
    #Context manager
    with app.app_context():
        db.create_all()
   
    app.run(debug=True)