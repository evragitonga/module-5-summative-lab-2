from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.ext.associationproxy import association_proxy
from sqlalchemy.orm import validates
from datetime import date
db = SQLAlchemy()

class Exercise(db.Model):
    __tablename__ = "exercise"
    id = db.Column(db.Integer,primary_key=True)
    name = db.Column(db.String(100),nullable=False)
    category = db.Column(db.String(50),nullable=False)
    equipment_needed = db.Column(db.Boolean)
    workoutexercise = db.relationship("WorkoutExercise",back_populates="exercise")
    workouts = association_proxy(
        "workoutexercise",
        "workout",
        creator= lambda workout: WorkoutExercise(workout=workout)
    )
    
    
class Workout(db.Model):
    __tablename__ = "workout"
    id = db.Column(db.Integer,primary_key = True)
    date = db.Column(db.Date,default=date.today,nullable=False)
    duration_minutes = db.Column(db.Integer,nullable=False)
    notes = db.Column(db.String(300))
    workoutexercise = db.relationship("WorkoutExercise",back_populates="workout")
    exercises = association_proxy("workoutexercise","exercise", creator= lambda exercise: WorkoutExercise(exercise=exercise))
    
class WorkoutExercise(db.Model):
    __tablename__ = "workoutexercise"
    id = db.Column(db.Integer,primary_key=True)
    workout_id = db.Column(db.Integer,db.ForeignKey("workout.id"),nullable=False)
    exercise_id = db.Column(db.Integer,db.ForeignKey("exercise.id"),nullable=False)
    reps = db.Column(db.Integer)
    sets = db.Column(db.Integer)
    duration_seconds = db.Column(db.Integer)
    exercise = db.relationship("Exercise",back_populates="workoutexercise")
    workout = db.relationship("Workout",back_populates="workoutexercise")
    __table_args__ = (db.UniqueConstraint("workout_id","exercise_id",name="uq_workout_exercise"),)