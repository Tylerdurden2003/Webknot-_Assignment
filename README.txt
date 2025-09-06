
My name: Abhinav Gopal P
Project: Campus Event Reporting - Prototype for Webknot Technologies

This repository contains a small working prototype for the campus event reporting assignment.
I built the prototype focusing on required functionality: registration, attendance, feedback collection, and reporting.

What I implemented 
1.i built an API using Flask with endpoints to create events and students
2.I implemented registration ,Attendance marking and feedback submission flows
3.i Also implemented reporting endpoints so that i could get registration per event, attendance percentage, average feedback, and the top active students
4. i also seeded the data with a sample database for quick demonstration.

How to run:
1. Create venv and install dependencies: `pip install -r requirements.txt`
2. Initialize DB with sample data: The repository already includes `events.db` seeded with sample data.
3. Run the app: `python app.py`
4. Use the provided endpoints (curl/Postman) to test.

Personal remarks 
1.I have kept the basic design simple .Instead of making different databases for every college, i just added a college_id column in the tables, this makes the whole process a lot more simpler.
2.I also added unique constraints so that the same student cant register twice for the same college or give feedback twice.
3.this is just a basic prototype so its missing a lot of things. i used SQLite to make it simpler. if i were to do this in a real way, i would definitely choose postgrsql or something a lot more efficient and better.
4.this project helped me understand how student databases work and how do i set up event reportings in campus and also made me understand the use of APIs and how i create endpoints for events and students