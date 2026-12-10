from flask import Flask, make_response
from flask_migrate import Migrate
from models import Exercise,Workout,WorkoutExercise,db

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config["SQLALCHEMY_ECHO"] = True

migrate = Migrate(app, db)

db.init_app(app)



if __name__ == '__main__':
    app.run(port=5555, debug=True)