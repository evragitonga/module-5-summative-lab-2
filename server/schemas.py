from marshmallow import Schema,fields,validate,post_load
from models import Workout,Exercise,WorkoutExercise

class WorkoutExerciseSchema(Schema):
    id = fields.Integer(dump_only=True)
    reps = fields.Integer(allow_none=True,validate=validate.Range(min=8,max=20))
    sets = fields.Integer(allow_none=True,validate=validate.Range(min=2,max=4))
    duration_seconds = fields.Integer(allow_none=True,validate=validate.Range(min=30,max=90))


class ExerciseSchema(Schema):
    id = fields.Integer(dump_only=True)
    name = fields.String(required=True,validate=validate.Length(min=2,max=100))
    category = fields.String(required=True,validate=validate.Length(min=2,max=50))
    equipment_needed = fields.Boolean()
    workoutexercise = fields.List(fields.Nested(WorkoutExerciseSchema))
    workouts = fields.List(fields.Nested("WorkoutSchema",only=("id","date","duration_minutes","notes")))

class WorkoutSchema(Schema):
    id = fields.Integer(dump_only=True)
    date = fields.Date(required=True)
    duration_minutes = fields.Integer(required=True,validate=validate.Range(min=25,max=60))
    notes = fields.String(allow_none=True,validate=validate.Length(max=300))
    workoutexercise = fields.List(fields.Nested(WorkoutExerciseSchema))
    exercises = fields.List(fields.Nested(ExerciseSchema,only=("id","name","category","equipment_needed")))
    
class WorkoutCreateSchema(Schema):
    date = fields.Date(required=True)
    duration_minutes = fields.Integer(required=True,validate=validate.Range(min=25,max=60))
    notes = fields.String(allow_none=True,validate=validate.Length(max=300))
    
    @post_load
    def make_workout(self,data,**kwargs):
        workout = Workout(**data)
        return workout
        
class ExerciseCreateSchema(Schema):
    name = fields.String(required=True,validate=validate.Length(min=2,max=100))
    category = fields.String(required=True,validate=validate.Length(min=2,max=50))
    equipment_needed = fields.Boolean()
    
    @post_load
    def make_exercise(self,data,**kwargs):
        exercise = Exercise(**data)
        return exercise
    
class CreateWorkoutExerciseSchema(Schema):
    reps = fields.Integer(allow_none=True,validate=validate.Range(min=8,max=20))
    sets = fields.Integer(allow_none=True,validate=validate.Range(min=2,max=4))
    duration_seconds = fields.Integer(allow_none=True,validate=validate.Range(min=30,max=90))
    
    @post_load
    def make_workout_exercise(self,data,**kwargs):
        workout_exercise = WorkoutExercise(**data)
        return workout_exercise
