# Patient Management API

A REST API built with FastAPI to manage patient records. Data is stored in a SQLite database accessed through SQLAlchemy, BMI and a health verdict are calculated automatically, and changes to records require a login (JWT).

## Features
- Create, view, update and delete patient records
- Automatic BMI and verdict (Underweight / Normal / Overweight / Obese)
- Sort patients by height, weight or BMI and order by asc or desc
- Search patients with combinable filters
- User registration and login with JWT tokens
- Passwords are stored as Argon2 hashes, never in plain text
- Input validation with Pydantic
- Request timing and audit logging
- Interactive API docs at `/docs`

## Endpoints

| Method | Endpoint | Login required | Description |
|---|---|---|---|
| GET | `/` | No | Welcome message |
| GET | `/about` | No | About the API |
| POST | `/register` | No | Create a user account |
| POST | `/login` | No | Log in and get an access token |
| GET | `/view` | No | View all patients |
| GET | `/patient/{patient_id}` | No | View one patient |
| GET | `/sort?sort_by=bmi&order=desc` | No | Sort by height, weight or bmi and order by asc or desc |
| GET | `/search` | No | Filter by `city` , `gender`, `min_age`, `max_age`, `verdict`. Filters can be combined, e.g. `/search?city=Delhi&min_age=25` |
| POST | `/create` | Yes | Add a new patient |
| PUT | `/edit/{patient_id}` | Yes | Update a patient |
| DELETE | `/delete/{patient_id}` | Yes | Delete a patient |

## Authentication

1. Register with `POST /register` and a JSON body: `{"username": "riya", "password": "secret123"}` .
2. In `/docs`, click the **Authorize** button, then enter your username and password.
3. Protected endpoints (create, edit, delete) now work. Without logging in, they return 401.

Login returns a token that expires after 30 minutes. To use the API outside `/docs`, send the header `Authorization: Bearer <token>`.

## Sample patient

```json
{
  "id": "P001",
  "name": "Riya",
  "city": "Delhi",
  "age": 22,
  "gender": "female",
  "height": 1.65,
  "weight": 58
}
```

`bmi` and `verdict` are computed by the API, so they are not sent in the request.

## How to run

```
python -m venv venv
venv\Scripts\activate
fastapi dev main.py
```
Run these from inside the `patient_management_api` folder. The SQLite database (`patient.db`) is created automatically on the first run.

Then open http://127.0.0.1:8000/docs to try the endpoints.

## Tech used
Python, FastAPI, Pydantic, SQLite, SQLAlchemy, PyJWT, pytest

## Project structure

```
patient_management_api/
├── main.py            # creates the app and includes the routers
├── database.py        # engine, session and get_db dependency
├── models.py          # SQLAlchemy tables (patients and users)
├── schemas.py         # Pydantic models (Patient, PatientUpdate, UserCreate)
├── security.py        # password hashing, JWT creation and verification
├── utils.py           # timer and audit decorators for logging
├── routers/
│   ├── patients.py    # patient endpoints
│   └── auth.py        # register and login endpoints
├── tests/
│   ├── conftest.py      # test database and login fixtures
│   └── test_api.py      # API tests
├── pytest.ini
└── .env.example       # template for your own .env
```