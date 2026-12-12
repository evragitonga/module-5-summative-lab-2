from flask import Flask, make_response,jsonify,request
from flask_migrate import Migrate
from models import Exercise,Workout,WorkoutExercise,db
from schemas import WorkoutExerciseSchema,WorkoutSchema,ExerciseSchema,WorkoutCreateSchema,ExerciseCreateSchema,CreateWorkoutExerciseSchema
from marshmallow import ValidationError

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config["SQLALCHEMY_ECHO"] = True

migrate = Migrate(app, db)

db.init_app(app)

@app.route("/",methods=["GET"])
def Home():
    return make_response(jsonify({
        'message':"Welcome"
    })),200
    
@app.route("/workouts",methods=['GET'])
def get_workouts():
    workouts = Workout.query.all()
    workout_data = WorkoutSchema(many=True).dump(workouts)
    return make_response(jsonify(workout_data)),200

@app.route("/workouts/<int:id>",methods=['GET'])
def get_workout(id):
    workout = Workout.query.get(id)
    if workout is None:
        return make_response(jsonify({"error":"Workout not found"})),404
    return make_response(jsonify(WorkoutSchema().dump(workout))),200

@app.route("/workouts",methods=['POST'])
def create_workout():
    data = request.get_json()
    try:
        workout = WorkoutCreateSchema().load(data)
        db.session.add(workout)
        db.session.commit()
        workout_data = WorkoutSchema().dump(workout)
        
        return make_response(jsonify(workout_data)),201
    except ValidationError as error:
        return make_response(jsonify(error.messages)),400
    

@app.route("/workouts/<int:id>",methods=['DELETE'])
def delete_workout(id):
    workout = Workout.query.get(id)
    if workout is None:
        return make_response(jsonify({"error":"Workout not found"})),404
    
    db.session.delete(workout)
    db.session.commit()
    
    return make_response(jsonify(WorkoutSchema().dump(workout))),200
    


@app.route("/exercises",methods=['GET'])
def get_exercises():
    exercises = Exercise.query.all()
    exercise_data = ExerciseSchema(many=True).dump(exercises)
    return make_response(jsonify(exercise_data)),200

@app.route("/exercises/<int:id>",methods=['GET'])
def get_exercise(id):
    exercise = Exercise.query.get(id)
    if exercise is None:
        return make_response(jsonify({"error":"Exercise not found"})),404
    return make_response(jsonify(ExerciseSchema().dump(exercise))),200

@app.route("/exercises",methods=['POST'])
def create_exercises():
    data = request.get_json()
    
    try:
        exercise = ExerciseCreateSchema().load(data)
        db.session.add(exercise)
        db.session.commit()
        exercise_data = ExerciseSchema().dump(exercise)
        
        return make_response(jsonify(exercise_data)),201
    except ValidationError as error:
        return make_response(jsonify(error.messages)),400
    
@app.route("/exercises/<int:id>",methods=['DELETE'])
def delete_exercise(id):
    exercise = Exercise.query.get(id)

    if exercise is None:
        return make_response(jsonify({"error":"Exercise not found"})),404
    
    db.session.delete(exercise)
    db.session.commit()
    
    return make_response(jsonify(ExerciseSchema().dump(exercise))),200

@app.route("/workout-exercise")
def get_workout_exercises():
    workout_exercises = WorkoutExercise.query.all()
    return make_response(jsonify(WorkoutExerciseSchema(many=True).dump(workout_exercises))),200

@app.route("/workouts/<int:w_id>/exercises/<int:e_id>/workout_exercises",methods=['POST'])
def add_exercise_to_workout(w_id,e_id):
    workout = Workout.query.get(w_id)
    exercise = Exercise.query.get(e_id)
    
    if workout is None or exercise is None:
        return make_response(jsonify({"error":"Workout or exercise not found"})),400
    
    data = request.get_json()
    
    try:
        workout_exercise = CreateWorkoutExerciseSchema().load(data)
        workout_exercise.workout = workout
        workout_exercise.exercise = exercise
        db.session.add(workout_exercise)
        db.session.commit()
        workout_exercise_data = WorkoutExerciseSchema().dump(workout_exercise)
        
        return make_response(jsonify(workout_exercise_data)),201
    except ValidationError as error:
        return make_response(jsonify(error.messages)),400
    
if __name__ == '__main__':
    app.run(port=5555, debug=True)