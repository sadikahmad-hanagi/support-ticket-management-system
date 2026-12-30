# Support Ticket Management System

A full-stack support ticket management application built with Django that enables customers to raise support requests and support agents to manage, track, and resolve them through a structured workflow.

## Live Demo

[View Live Application](https://support-ticket-system-th5p.onrender.com/)

> The application is hosted on Render's free tier. The initial request may take longer due to cold starts.

## Features

### Customer

- Account registration, login, and logout.
- Create support tickets with categories and priority levels.
- View and track submitted tickets.
- Communicate with support agents through ticket conversations.
- Access only personally submitted tickets.

### Support Agent

- Access a centralized ticket management queue.
- Filter support tickets.
- Manage ticket assignments.
- Update ticket status through a controlled workflow.
- Respond to customer messages.
- View and manage customer support requests.

### Security and Validation

- Role-based access control (RBAC).
- Django authentication and password hashing.
- Object-level authorization for ticket access.
- CSRF protection.
- Server-side form validation.
- Controlled ticket status transitions.
- Environment-based secret management.
- HTTPS enforcement and secure cookies in production.

## Tech Stack

| Component | Technology |
|---|---|
| Backend | Python, Django |
| Frontend | HTML, Tailwind CSS, Django Templates |
| Development Database | SQLite |
| Production Database | PostgreSQL (Neon) |
| Application Server | Gunicorn |
| Static File Serving | WhiteNoise |
| Deployment | Render |
| Version Control | Git, GitHub |
| Testing | Django Test Framework |

## System Architecture

```mermaid
flowchart TD
    A[Customer / Support Agent] --> B[Browser]
    B -->|HTTPS| C[Render]
    C --> D[Gunicorn]
    D --> E[Django Application]
    E --> F[Accounts App]
    E --> G[Tickets App]
    E --> H[WhiteNoise]
    F --> I[(PostgreSQL - Neon)]
    G --> I
    H --> J[Static Assets]
```

The application follows Django's Model-View-Template (MVT) architecture, with separate applications for account management and ticket management.

## Database Design

The application uses three primary models:

| Model | Responsibility |
|---|---|
| User | Authentication and customer/agent roles |
| Ticket | Support requests, assignment, priority, and status |
| TicketMessage | Conversations between customers and agents |

```mermaid
erDiagram
    USER ||--o{ TICKET : creates
    USER o|--o{ TICKET : assigned_to
    USER ||--o{ TICKET_MESSAGE : authors
    TICKET ||--o{ TICKET_MESSAGE : contains
```

Django ORM manages database relationships, queries, and migrations.

## Ticket Lifecycle

```mermaid
stateDiagram-v2
    [*] --> OPEN
    OPEN --> IN_PROGRESS
    OPEN --> CLOSED
    IN_PROGRESS --> RESOLVED
    IN_PROGRESS --> CLOSED
    RESOLVED --> IN_PROGRESS
    RESOLVED --> CLOSED
    CLOSED --> [*]
```

Status transitions are validated on the server to prevent invalid workflow changes. Closed tickets cannot transition to another status.

## Project Structure

```text
support-ticket-management-system/
├── accounts/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   └── templates/
├── tickets/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   └── templates/
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── theme/
├── .env.example
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

## Local Installation

### 1. Clone the repository

```bash
git clone https://github.com/sadikahmad-hanagi/support-ticket-management-system.git
cd support-ticket-management-system
```

### 2. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

For Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a local environment file:

```bash
cp .env.example .env
```

Generate a Django secret key:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Configure `.env`:

```dotenv
SECRET_KEY=your_generated_secret_key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

SQLite is used for local development when `DATABASE_URL` is not configured.

Never commit the `.env` file or production credentials to version control.

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Create an administrator

```bash
python manage.py createsuperuser
```

### 7. Start the development server

```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000/`.

## User Roles

Public registration creates customer accounts only.

Support agent accounts are created by an administrator through the Django admin interface at `/admin/`. The administrator assigns the appropriate agent role to the user.

This prevents users from granting themselves elevated privileges through public registration.

## Automated Testing

The project includes 39 automated tests covering important application behavior, including:

- Authentication and customer registration.
- Role-based permissions.
- Ticket creation and access control.
- Ticket assignment.
- Ticket status transitions.
- Ticket messaging and validation.

Run the test suite:

```bash
python manage.py test
```

Run Django's system checks:

```bash
python manage.py check
```

## Production Deployment

The application is deployed using Render with a Neon PostgreSQL database.

Production configuration includes:

- Gunicorn as the WSGI application server.
- WhiteNoise for static file serving.
- PostgreSQL with encrypted database connections.
- Environment-based configuration.
- HTTPS redirects and secure cookies.
- Automatic deployment through GitHub integration.

### Build Command

```bash
pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate --noinput
```

### Start Command

```bash
gunicorn config.wsgi:application --bind 0.0.0.0:$PORT
```

### Production Environment Variables

| Variable | Purpose |
|---|---|
| SECRET_KEY | Django cryptographic signing key |
| DEBUG | Disabled in production |
| ALLOWED_HOSTS | Authorized application hostnames |
| DATABASE_URL | PostgreSQL connection string |
| PYTHON_VERSION | Python runtime version |
| WEB_CONCURRENCY | Number of Gunicorn workers |

## Engineering Highlights

- Custom Django user model with customer and agent roles.
- Separation of authentication and ticket management responsibilities.
- Object-level authorization to prevent unauthorized ticket access.
- Server-side enforcement of business rules.
- Relational database design using foreign keys.
- Automated regression testing.
- Dependency vulnerability auditing.
- Separate development and production configurations.

## Future Improvements

- Email notifications for ticket updates.
- Email verification and password recovery.
- Ticket search and pagination.
- Rate limiting for public endpoints.
- Ticket activity and audit history.
- Agent performance and ticket analytics.

## Author

**Sadik Ahmad**

[GitHub Profile](https://github.com/sadikahmad-hanagi)