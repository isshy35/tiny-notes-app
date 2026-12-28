
# Tiny Notes App

A simple Python Flask application packaged with Docker.

## Features

- GET / - Returns a welcome message.
- GET /notes - Returns a list of notes.
- GET /health - Returns application health status.

## Technologies

- Python 3.12
- Flask
- Docker
- Git and GitHub

## Run Locally

Clone the repository:

    git clone https://github.com/YOUR_USERNAME/tiny-notes-app.git

Enter the project directory:

    cd tiny-notes-app

Create a virtual environment:

    python3 -m venv venv

Activate the environment:

    source venv/bin/activate

Install dependencies:

    pip install -r requirements.txt

Start the application:

    python app.py

Open http://localhost:8000

## Build Docker Image

    docker build -t devdeploy .

## Run Docker Container

    docker run -d -p 8000:8000 --name devdeploy-app devdeploy

## Test Endpoints

- http://localhost:8000/
- http://localhost:8000/notes
- http://localhost:8000/health

## View Container Logs

    docker logs devdeploy-app

## Stop Container

    docker stop devdeploy-app

## Remove Container

    docker rm devdeploy-app
