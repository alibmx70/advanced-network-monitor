Advanced Network Monitor

A full-stack web application for real-time network monitoring. It uses a Django REST API backend to poll network devices via the Simple Network Management Protocol (SNMP) and displays the data on a dynamic, interactive dashboard built with React and Chart.js.



Dashboard Screenshot



✨ Features

SNMP Polling: Collects key metrics (e.g., interface traffic, system uptime) from network devices.

Real-time Dashboard: Displays live device status and performance data.

Interactive Charts: Visualizes network traffic trends over time using Chart.js.

Device Management: Easily add and manage the network devices you want to monitor.

RESTful API: A clean API separates the backend logic from the frontend, allowing for future integrations.

🛠️ Tech Stack

Backend

Framework: Django, Django REST Framework

Network Library: pysnmp (for SNMP communication)

Database: SQLite (default), easily configurable for PostgreSQL

Frontend

Library: React

Charts: Chart.js with react-chartjs-2

HTTP Client: Axios

Styling: CSS

🚀 How to Run

Backend Setup

Navigate to the backend directory:

cd backend

Create and activate a virtual environment:

python -m venv venvsource venv/bin/activate  # On Windows: `venv\\Scripts\\activate`

Install dependencies:

pip install -r requirements.txt

Run database migrations:

python manage.py makemigrationspython manage.py migrate

Create a superuser to access the admin panel (to add devices):

python manage.py createsuperuser

Run the Django development server:

python manage.py runserver

The API will be available at http://127.0.0.1:8000/api/.

Frontend Setup

Open a new terminal and navigate to the frontend directory:

cd frontend

Install dependencies:

npm install

Start the React development server:

npm start

The dashboard should open in your browser at http://localhost:3000.

Adding a Device to Monitor

Go to http://127.0.0.1:8000/admin/.

Log in with the superuser credentials you created.

Under "Devices", click "Add" next to "Devices".

Enter a Name, the IP address, and the correct SNMP community string for your device.

Save the device. It should now appear on the React dashboard.

📈 Future Enhancements

&nbsp;Scheduled Polling: Use a task queue like Celery to poll devices automatically every minute.

&nbsp;Alerting System: Implement email or Slack notifications when a device goes down or traffic exceeds a threshold.

&nbsp;User Authentication: Add user accounts and role-based access to the dashboard.

&nbsp;More Metrics: Add support for monitoring CPU, memory, and temperature from devices.

&nbsp;Dockerization: Containerize the entire application for easy deployment.

👨‍💻 Developer

Ali Sharifi



LinkedIn

GitHub

