# Ballot-System

**Ballot-System** is a secure, transparent, and user-friendly electronic voting platform designed to conduct fair and efficient elections within private organizations. It ensures data integrity, voter anonymity (via HMAC + SHA256 double-hashing), and real-time result tracking.

## 🚀 Key Features

*   **Secure Authentication**: JWT-based (access + refresh tokens) with bcrypt password hashing.
*   **Role-Based Access Control**: Four-tier RBAC — Super Admin, Org Admin, Election Manager, Voter.
*   **Election Management**: Create and manage multiple elections with configurable time windows and candidates.
*   **Anonymous Voting**: HMAC-SHA256 vote tokens ensure votes cannot be traced back to voters.
*   **Duplicate Prevention**: Three-level check using HMAC tokens, database unique constraints, and employee ID-based identity.
*   **Global Voter Registration**: Voters register once (with an employee ID) and are automatically eligible for all elections.
*   **Real-time Results**: Live tracking of vote counts after elections are closed.
*   **Responsive Design**: Accessible on desktop and mobile devices.

## 🛠 Tech Stack

*   **Backend**: Python (FastAPI Framework)
*   **ORM**: SQLAlchemy 2.x
*   **Database**: SQLite (development) / PostgreSQL (production)
*   **API Validation**: Pydantic v2
*   **Authentication**: JWT (python-jose) + bcrypt
*   **Production Server**: Gunicorn + Uvicorn (ASGI)
*   **Frontend**: HTML5, CSS3, Vanilla JavaScript

## 📦 Installation & Setup

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/alokaher31/Ballot-System.git
    cd Ballot-System
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up environment variables:**
    ```bash
    cp .env.example .env
    # Edit .env and change the secret keys for production
    ```

5.  **Start the development server:**
    ```bash
    uvicorn app.main:app --reload
    ```
    > Tables are created automatically on startup. A default super admin account is seeded with the credentials in your `.env` file.

6.  **Access the application:**
    *   App: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
    *   API Docs (Swagger): [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
    *   Default admin login: `admin@votingplatform.com` / `Admin@123456`

## 📂 Project Structure

```
├── app/
│   ├── main.py              # FastAPI entry point
│   ├── api/                  # API route handlers
│   ├── core/                 # Config, security, dependencies
│   ├── models/               # SQLAlchemy ORM models
│   ├── repositories/         # Data access layer
│   ├── schemas/              # Pydantic validation schemas
│   └── services/             # Business logic layer
├── frontend/
│   ├── css/                  # Stylesheets
│   ├── js/                   # JavaScript modules
│   └── *.html                # Page templates
├── requirements.txt
├── .env.example
└── README.md
```

## 🔒 Security

*   **Vote Anonymity**: Uses a two-layer hashing scheme — `HMAC(secret, user:election)` → `SHA256(hmac_output)`. Even if the database is compromised, votes cannot be traced to voters.
*   **Password Security**: bcrypt with auto-generated salt.
*   **JWT Tokens**: Short-lived access tokens (15 min) with long-lived refresh tokens (7 days).

## 🤝 Contributing

Contributions are welcome! Please fork the repository and create a pull request with your changes.

## 📄 License

This project is licensed under the MIT License.
