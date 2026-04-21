from flask import Flask, request
from flask_migrate import Migrate
from datetime import datetime

from models import db, Workout, Exercise, WorkoutExercise
from schemas import WorkoutSchema, ExerciseSchema, WorkoutExerciseSchema

# ---------------- APP SETUP ----------------
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
migrate = Migrate(app, db)

# ---------------- SCHEMAS ----------------
workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)

exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)

workout_exercise_schema = WorkoutExerciseSchema()


# =====================================================
#                    WORKOUT ROUTES
# =====================================================

# GET all workouts
@app.route('/workouts', methods=['GET'])
def get_workouts():
    workouts = Workout.query.all()
    return workouts_schema.dump(workouts), 200


# GET single workout
@app.route('/workouts/<int:id>', methods=['GET'])
def get_workout(id):
    workout = Workout.query.get(id)

    if not workout:
        return {"error": "Workout not found"}, 404

    return workout_schema.dump(workout), 200


# CREATE workout
@app.route('/workouts', methods=['POST'])
def create_workout():
    try:
        data = request.json

        workout = Workout(
            date=datetime.strptime(data['date'], "%Y-%m-%d"),
            duration_minutes=data['duration_minutes'],
            notes=data.get('notes')
        )

        db.session.add(workout)
        db.session.commit()

        return workout_schema.dump(workout), 201

    except Exception as e:
        return {"error": str(e)}, 400


# DELETE workout
@app.route('/workouts/<int:id>', methods=['DELETE'])
def delete_workout(id):
    workout = Workout.query.get(id)

    if not workout:
        return {"error": "Workout not found"}, 404

    db.session.delete(workout)
    db.session.commit()

    return {"message": "Workout deleted"}, 200


# =====================================================
#                    EXERCISE ROUTES
# =====================================================

# GET all exercises
@app.route('/exercises', methods=['GET'])
def get_exercises():
    exercises = Exercise.query.all()
    return exercises_schema.dump(exercises), 200


# GET single exercise
@app.route('/exercises/<int:id>', methods=['GET'])
def get_exercise(id):
    exercise = Exercise.query.get(id)

    if not exercise:
        return {"error": "Exercise not found"}, 404

    return exercise_schema.dump(exercise), 200


# CREATE exercise
@app.route('/exercises', methods=['POST'])
def create_exercise():
    try:
        data = request.json

        exercise = Exercise(
            name=data['name'],
            category=data['category'],
            equipment_needed=data.get('equipment_needed', False)
        )

        db.session.add(exercise)
        db.session.commit()

        return exercise_schema.dump(exercise), 201

    except Exception as e:
        return {"error": str(e)}, 400


# DELETE exercise
@app.route('/exercises/<int:id>', methods=['DELETE'])
def delete_exercise(id):
    exercise = Exercise.query.get(id)

    if not exercise:
        return {"error": "Exercise not found"}, 404

    db.session.delete(exercise)
    db.session.commit()

    return {"message": "Exercise deleted"}, 200


# =====================================================
#        ADD EXERCISE TO WORKOUT (JOIN TABLE)
# =====================================================

@app.route('/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises', methods=['POST'])
def add_exercise_to_workout(workout_id, exercise_id):
    try:
        data = request.json

        workout = Workout.query.get(workout_id)
        exercise = Exercise.query.get(exercise_id)

        if not workout or not exercise:
            return {"error": "Workout or Exercise not found"}, 404

        workout_exercise = WorkoutExercise(
            workout_id=workout_id,
            exercise_id=exercise_id,
            reps=data.get('reps', 0),
            sets=data.get('sets', 0),
            duration_seconds=data.get('duration_seconds', 0)
        )

        db.session.add(workout_exercise)
        db.session.commit()

        return workout_exercise_schema.dump(workout_exercise), 201

    except Exception as e:
        return {"error": str(e)}, 400


# =====================================================
#                    RUN SERVER
# =====================================================
if __name__ == '__main__':
    app.run(port=5555, debug=True)