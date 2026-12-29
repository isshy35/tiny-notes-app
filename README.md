
# Tiny Notes App

A Python Flask Notes API powered by PostgreSQL and Docker Compose.

## Features

- GET / - Welcome message.
- GET /notes - Retrieve all saved notes.
- POST /notes - Create a new note.
- GET /health - Application health check.
- PostgreSQL database storage.
- Persistent database volume.
- Automatic database table creation.
- Database connection retries.
- Docker Compose orchestration.

## Technologies

- Python 3.12
- Flask
- PostgreSQL 16
- Psycopg
- Docker
- Docker Compose

## Project Setup

Clone the repository:

    git clone https://github.com/YOUR_USERNAME/tiny-notes-app.git

Enter the project directory:

    cd tiny-notes-app

Create your environment file:

    Copy-Item .env.example .env

Edit the .env file and configure your database credentials.

## Start the Application

Build and start both services:

    docker compose up --build

Run in the background:

    docker compose up -d --build

## API Endpoints

Welcome:

    GET http://localhost:8000/

Retrieve notes:

    GET http://localhost:8000/notes

Create a note:

    POST http://localhost:8000/notes

Example JSON body:

    {
      "content": "My first PostgreSQL note"
    }

Health check:

    GET http://localhost:8000/health

## Database Persistence

PostgreSQL data is stored in a named Docker volume
called postgres_data.

The database data remains available when containers
are stopped and recreated.

## Useful Docker Commands

View running services:

    docker compose ps

View application logs:

    docker compose logs app

View database logs:

    docker compose logs db

Stop services:

    docker compose down

Stop and rebuild:

    docker compose up -d --build

Remove containers and database volume:

    docker compose down -v

Warning: The last command deletes the persistent database data.

## Environment Variables

Copy .env.example to .env and configure:

- POSTGRES_DB
- POSTGRES_USER
- POSTGRES_PASSWORD

Never commit your actual .env file.
