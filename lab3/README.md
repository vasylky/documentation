# Laboratory Work 2 — Backend Application

## Description

The application implements a backend system with a **three-layer architecture**:

- **Presentation layer** (Controller) — interfaces only, no logic
- **Business logic layer** (Service) — reads CSV via DAL, creates models, saves to DB
- **Data access layer** (Repository) — ORM operations + CSV file reading

Communication between layers uses **interfaces** (abstract classes), **IoC** and **Dependency Injection** patterns.

## Technologies

- Python
- Django
- PostgreSQL
- psycopg2

## Project Structure

```
core/
├── model/
│   └── conversation.py          # Django ORM model
├── repository/
│   ├── conversation_repository.py       # DAL interface (ABC)
│   └── conversation_repository_impl.py  # DAL ORM implementation
├── service/
│   ├── conversation_service.py          # BLL interface (ABC)
│   └── conversation_service_impl.py     # BLL implementation (uses DI)
├── controller/
│   └── conversation_controller.py       # PL interface (ABC, no logic)
├── util/
│   ├── csv_generator.py         # Standalone CSV generator (1000 rows)
│   └── csv_reader.py            # CSV file reader (DAL)
├── management/commands/
│   └── import_csv.py            # Management command to run import
├── views.py                     # Django views (thin wrappers)
└── urls.py                      # URL routing
```

## Running the Application

1. Create virtualenv and install dependencies:

```bash
python3 -m venv venv
source venv/bin/activate
pip install django psycopg2-binary faker
```

2. Create PostgreSQL database:

```bash
createdb lab2
```

3. Apply migrations:

```bash
python manage.py makemigrations
python manage.py migrate
```

4. Generate CSV file (1000 rows):

```bash
python -m core.util.csv_generator
```

5. Import CSV into database:

```bash
python manage.py import_csv
```

6. Run the server:

```bash
python manage.py runserver
```

## API Endpoints

Import CSV data:

```
POST /conversations/import/
```

Get all conversations:

```
GET /conversations/
```
