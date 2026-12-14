# Workout Application Backend

## Description

A Flask REST API for managing workouts and exercises.

The application uses Flask, SQLAlchemy and Marshmallow to store, manage, validate and serialize workout and exercise data.

It supports creating, viewing and deleting workouts and exercises, as well as adding exercises to workouts with reps, sets and duration information.

## Technologies Used

- Python
- Flask
- Flask-SQLAlchemy
- Flask-Migrate
- SQLAlchemy
- Marshmallow
- SQLite
- Faker

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/evragitonga/module-5-summative-lab-2.git
cd module-5-summative-lab-2/
cd server/
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Set up the database
Apply migrations:

```bash
flask db upgrade
```

### 6. Seed the database

```bash
python seed.py
```

This creates sample exercises, workouts and workout-exercise associations.

## Running the Application

```bash
python app.py
```

The application runs at `http://127.0.0.1:5555`.

## API Endpoints

### Home
- `GET /` – Returns a welcome message.

### Workouts
- `GET /workouts` – Gets all workouts. 
- `GET /workouts/<id>` – Gets one workout and its associated exercises.
- `POST /workouts` – Creates a workout.
- `DELETE /workouts/<id>` – Deletes a workout.

### Exercises
- `GET /exercises` – Gets all exercises.
- `GET /exercises/<id>` – Gets one exercise and its associated workouts.
- `POST /exercises` – Creates an exercise.
- `DELETE /exercises/<id>` – Deletes an exercise.

### Workout Exercises
- `GET /workout-exercise` – Gets all workout-exercise associations.
- `POST /workouts/<w_id>/exercises/<e_id>/workout_exercises` – Adds an exercise to a workout with reps, sets and duration_seconds.

### How to send date ###
- in workouts in the date field send date in this format "YYYY-MM-DD"
## Project Structure

```text
app.py
models.py
schemas.py
seed.py
migrations/
instance/
requirements.txt
README.md
.gitignore
```

## Dependencies

Project dependencies are listed in `requirements.txt`.

Main dependencies include Flask, Flask-SQLAlchemy, Flask-Migrate, SQLAlchemy, Marshmallow and Faker.
