# Workout Backend API

## Description
Flask backend for managing workouts and exercises.

## Setup
pipenv install  
pipenv shell  

## Database
flask db init  
flask db migrate -m "init"  
flask db upgrade  
python seed.py  

## Run
python app.py  

## Endpoints

GET /workouts  
POST /workouts  
DELETE /workouts/<id>  

GET /exercises  
POST /exercises  
DELETE /exercises/<id>  

POST /workouts/<workout_id>/exercises/<exercise_id>/workout_exercises  