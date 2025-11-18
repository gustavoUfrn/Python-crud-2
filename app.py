from flask import Flask, render_template, redirect, request 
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

    if request.method == 'POST':

        currentTaks = request.form['content']
        newTask = myTasks(content=currentTaks)

        try:
            db.session.add(newTask)
            db.session.commit()
            return redirect("/")
        except Exception as e:
            print(f"ERROR:{e}")
            return f"ERROR:{e}"

    else: 
        tasks = myTasks.query.order_by(myTasks.createdAt).all()
        return render_template('index.html', tasks=tasks)
    
@app.route('/delete/<int:id>')
def deletar(id:int):
    deletar_task = myTasks.query.get_or_404(id)
    try:
        db.session.delete(deletar_task)
        db.session.commit()
        return redirect("/")
    except Exception as e:
            print(f"ERROR:{e}")
            return f"ERROR:{e}"

if __name__ == "__main__":
    #Context manager
    with app.app_context():
        db.create_all()
   
    app.run(debug=True)