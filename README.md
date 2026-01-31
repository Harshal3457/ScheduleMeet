📅 Google Meet Scheduling System

A full-stack application to schedule and manage Google Meet sessions using FastAPI for the backend and React for the frontend.
The system allows users to create meetings, manage schedules, and automatically generate Google Meet links.

🚀 Features

Create and schedule Google Meet meetings

Automatic Google Meet link generation

Manage upcoming and past meetings

Secure backend APIs using FastAPI

Clean and responsive React frontend

Real-time schedule handling

Scalable and modular project structure

🛠 Tech Stack
Backend

FastAPI

Python

Google Calendar / Meet API

JWT Authentication

SQLAlchemy

Frontend

React.js

Axios

Tailwind CSS

React Router

🧠 How It Works

User schedules a meeting from the React UI

Request is sent to FastAPI backend

Backend integrates with Google APIs

Google Meet link is generated automatically

Meeting details are stored and displayed in UI

📂 Project Structure
backend/
 ├── app/
 │   ├── routers/
 │   ├── services/
 │   ├── models/
 │   └── main.py

frontend/
 ├── src/
 │   ├── pages/
 │   ├── components/
 │   ├── api/
 │   └── App.jsx

⚙️ Setup Instructions
Backend
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload

Frontend
cd frontend
npm install
npm run dev

🔐 Environment Variables

Create a .env file and configure:

Google API credentials

Database URL

JWT Secret Key

📌 Use Cases

Online classes

Team meetings

Client calls

Academic scheduling

Corporate meetings

✨ Highlights

Clean API design

Separation of concerns (services, routers)

Real-world Google API integration

Resume & production ready project

👨‍💻 Author

Harshal Balu Chaudhari
MCA | Full Stack Developer
📍 Pune, India

