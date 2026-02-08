# 🐳 Dockerized Full-Stack Task Manager

A complete, production-ready containerization of a Full-Stack application featuring **Python Flask**, **React**, and **REST API with JWT Authentication**.

## 🚀 Project Overview

This project demonstrates professional orchestration of multiple services using **Docker** and **Docker Compose**. It encapsulates a real-world task management system into isolated, portable containers.

### Key Components:
- **Backend**: Python Flask API with JWT Authentication
- **Frontend**: React 18 with modern UI and Axios integration
- **Infrastructure**: Multi-container Docker setup with isolated bridge network

## 🛠️ Tech Stack

- **Backend**: Python, Flask, Flask-JWT-Extended, Flask-CORS, Bcrypt
- **Frontend**: JavaScript, React 18, Axios
- **DevOps**: Docker, Docker Compose
- **Security**: JWT tokens, password hashing

## ⚙️ Quick Start

**Prerequisites:** Docker Desktop installed and running.

1. Clone the repository:
```bash
git clone https://github.com/NSPCdigital/fullstack-docker.git
cd fullstack-docker
Build and launch all services with one command:
Bash

docker-compose up --build
Access the application:
🌐 Frontend: http://localhost:3000
🔌 Backend API: http://localhost:5000
📖 API Documentation: http://localhost:5000/apidocs
📁 Project Structure
text

fullstack-docker/
├── backend/              # Python Flask API
│   ├── app.py           # Main application
│   ├── models.py        # Database models
│   ├── resources.py     # API endpoints
│   ├── config.py        # Configuration
│   └── Dockerfile       # Backend container instructions
├── frontend/            # React Application
│   ├── src/            # React components
│   ├── public/         # Static files
│   ├── package.json    # Dependencies
│   └── Dockerfile      # Frontend container instructions
└── docker-compose.yml  # Multi-container orchestration
🔧 Features
✅ User registration and authentication
✅ JWT token-based security
✅ Task CRUD operations
✅ Real-time UI updates
✅ Isolated Docker network
✅ One-command deployment
🐳 Docker Architecture
The application runs in two isolated containers:

Backend container (Python 3.11)
Frontend container (Node 18)
Both communicate via a dedicated Docker bridge network (app-network).

💻 Local Development
To stop containers:

Bash

docker-compose down
To rebuild after code changes:

Bash

docker-compose up --build
To view logs:

Bash

docker-compose logs -f
👨‍💻 Author
NSPC Digital

GitHub: @NSPCdigital
Website: nspcdigital.pl
Built with ❤️ to demonstrate modern DevOps practices and containerization.