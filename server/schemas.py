from marshmallow import Schema,fields,validate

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
    
