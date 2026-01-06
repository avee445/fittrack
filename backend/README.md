# FitTrack - Gym Management System (Backend)

A comprehensive gym management system designed to handle members, class scheduling, waitlists, subscriptions, and workout tracking.
Developed as a final project for Information Systems Management.

## 🚀 Key Features
1.  **Member Management:** Registration, profile updates, and validation (Israeli ID & Phone format).
2.  **Class Scheduling:** Smart booking system with an automatic **Waitlist** mechanism that promotes members upon cancellation.
3.  **Access Control (Check-in):** valid subscription validation and punch-card tracking.
4.  **Subscriptions & Payments:** Automated payment recording upon subscription assignment.
5.  **Workout Tracking:** * **Planning:** Trainers create structured workout plans.
    * **Logging:** Members log their actual performance (sets/reps/weight).
    * **History:** Full workout history tracking.

## 🛠️ Tech Stack
* **Language:** Python 3.12+
* **Framework:** Flask
* **Database:** MySQL (via SQLAlchemy ORM)
* **Validation:** Pydantic V2
* **Authentication:** Custom logic with password validation

## ⚙️ Installation & Setup

### 1. Install Requirements
Navigate to the `backend` folder and run:
```bash
pip install -r requirements.txt
2. Database Setup
Ensure your MySQL server is running and create a schema named fittrack. Update your .env or config.py file with your database credentials.

Initialize tables:

Bash

python init_db.py
Populate with dummy data (Seeds):

Bash

python seed.py
3. Run the Server
Bash

python run.py
The server will start at: http://127.0.0.1:5000

🧪 Testing
The system includes scripts to validate core flows:

python test_flow.py - Tests the waitlist and auto-promotion logic.

python test_members.py - Tests member creation validation (Regex).

python test_workouts.py - Tests workout logging and history.

Developed by Ayad Ibrahim | 2026