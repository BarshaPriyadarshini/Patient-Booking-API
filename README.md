# Patient Booking API

## Project Description
A REST API developed using Python, Django and Django REST Framework.

## Technologies Used
- Python
- Django
- Django REST Framework
- PostgreSQL / SQLite
- JWT Authentication
- Postman

## API Endpoint Reference

| Method | Endpoint | Function |
|---|---|---|
| POST | /api/register/ | Register patient |
| POST | /api/token/ | Login |
| POST | /api/token/refresh/ | Refresh JWT |
| GET | /api/doctors/ | View doctors |
| GET | /api/appointments/ | View appointments |
| POST | /api/appointments/ | Book appointment |
| GET | /api/appointments/2/ | Appointment details |
| POST | /api/appointments/2/cancel/ | Cancel appointment |

## Authentication
JWT Bearer Token Authentication.

## Testing
All API endpoints tested using Postman.

## Features

- Patient Registration
- Patient Login
- JWT Authentication
- Access Token Refresh
- View Available Doctors
- Book Doctor Appointments
- View Appointment Details
- Cancel Appointments
- Prevent Duplicate Bookings
- Appointment Date Validation

## Security

- Passwords are securely hashed.
- JWT Bearer Token Authentication.
- Protected API endpoints.
- Patients can access their own appointments.

## Installation

1. Clone the project.
2. Create a virtual environment.
3. Install dependencies.
4. Configure the database.
5. Run database migrations.
6. Start the Django development server.

## Project Status

Backend API development completed.
Postman API testing completed.