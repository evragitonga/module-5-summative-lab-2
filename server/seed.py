from faker import Faker

from app import app, db
from models import Exercise, Workout, WorkoutExercise

fake = Faker()
fake.seed_instance(42)

categories = ["Strength", "Cardio", "Core", "Flexibility"]
equipments_needed = [True, False]

exercise_data = [
    ("Push-ups", categories[0], equipments_needed[1]),
    ("Squats", categories[0], equipments_needed[1]),
    ("Dumbbell rows", categories[0], equipments_needed[0]),
    ("Jumping jacks", categories[1], equipments_needed[1]),
    ("Plank", categories[2], equipments_needed[1]),
    ("Bicycle crunches", categories[2], equipments_needed[1]),
    ("Lunges", categories[0], equipments_needed[1]),
    ("Mountain climbers", categories[1], equipments_needed[1]),
]

with app.app_context():
    db.session.query(WorkoutExercise).delete()
    db.session.query(Workout).delete()
    db.session.query(Exercise).delete()

    exercises = {
        name: Exercise(
            name=name,
            category=category,
            equipment_needed=equipment_needed,
        )
        for name, category, equipment_needed in exercise_data
    }

    workouts = [
        Workout(
            date=fake.date_between(start_date="-30d", end_date="today"),
            duration_minutes=fake.random_int(min=30, max=45),
            notes="Upper body strength",
        ),
        Workout(
            date=fake.date_between(start_date="-30d", end_date="today"),
            duration_minutes=fake.random_int(min=25, max=40),
            notes="Cardio and core",
        ),
        Workout(
            date=fake.date_between(start_date="-30d", end_date="today"),
            duration_minutes=fake.random_int(min=35, max=50),
            notes="Full-body circuit",
        ),
    ]

    workout_exercises = [
        (0, "Push-ups"),
        (0, "Dumbbell rows"),
        (0, "Plank"),
        (1, "Jumping jacks"),
        (1, "Bicycle crunches"),
        (1, "Mountain climbers"),
        (2, "Squats"),
        (2, "Lunges"),
        (2, "Push-ups"),
        (2, "Plank"),
    ]

    db.session.add_all(list(exercises.values()) + workouts)
    db.session.flush()
    db.session.add_all(
        WorkoutExercise(
            workout=workouts[workout_index],
            exercise=exercises[exercise_name],
            sets=fake.random_int(min=2, max=4),
            reps=(
                None
                if exercise_name in {"Plank", "Jumping jacks"}
                else fake.random_int(min=8, max=20)
            ),
            duration_seconds=(
                fake.random_int(min=30, max=90)
                if exercise_name in {"Plank", "Jumping jacks"}
                else None
            ),
        )
        for workout_index, exercise_name in workout_exercises
    )
    db.session.commit()