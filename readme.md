# Personal Bookmarks Manager

A full-stack web application built with **Flask + SQLAlchemy + Flask-Security-Too** (backend) and **Vue 3 + Vite + Axios** (frontend). Demonstrates user authentication, token-based API security, and CRUD operations.

[![Backend](https://img.shields.io/badge/Backend-Flask%203.0-red)](https://flask.palletsprojects.com/) [![Frontend](https://img.shields.io/badge/Frontend-Vue%203-green)](https://vuejs.org/) [![Database](https://img.shields.io/badge/DB-SQLite-blue)](https://sqlite.org/)

## Features

-  User registration & login with token-based authentication
-  CRUD operations for personal bookmarks (title, URL, description, tags)
-  Protected REST API endpoints
-  Vue 3 SPA with Vue Router & Axios interceptors
-  Responsive design
-  CORS enabled for frontend-backend communication

## Tech Stack

| Backend | Frontend | Database | Auth | Optional |
|---------------|---------------|--------------|---------------------|---------------|
| Flask | Vue 3 + Vite | SQLite | Flask-Security-Too | Celery + Redis|
| SQLAlchemy | Vue Router | Flask-Migrate| JWT Tokens | Background Jobs |
| Flask-CORS | Axios | | | |

## Project Structure

```
bookmarks-app/
├── backend/              # Flask API
│   ├── app/
│   │   ├── __init__.py
│   │   ├── models.py
│   │   ├── security.py
│   │   └── routes/
│   │       └── bookmarks.py
│   ├── config.py
│   ├── run.py           # Flask CLI
│   ├── wsgi.py          # Production WSGI
│   ├── migrations/      # DB migrations
│   └── requirements.txt
└── frontend/            # Vue 3 SPA
    ├── src/
    │   ├── views/
    │   ├── components/
    │   ├── api/http.js
    │   ├── router.js
    │   └── main.js
    ├── vite.config.js
    └── package.json
```

##  Quick Start

### 1. Backend Setup

```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/macOS
source venv/bin/activate

pip install -r requirements.txt
```

### 2. Initialize Database

```bash
# Windows
$env:FLASK_APP = "run.py"

# Linux/macOS
export FLASK_APP=run.py

flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

### 3. Start Backend

```bash
flask run
```

**Backend:** http://127.0.0.1:5000

### 4. Frontend Setup

```bash
cd ../frontend
npm install
npm run dev
```

**Frontend:** http://localhost:5173

### 5. Test Flow

1. Open [**http://localhost:5173**](http://localhost:5173)
2. **Register**: `test@example.com` / `password123`
3. **Login** → redirects to bookmarks
4. **Create/Edit/Delete** bookmarks

##  API Endpoints

| Method | Endpoint | Auth | Description |
|--------|------------------------------|-------|----------------------|
| POST | `/register` | No | Create user account |
| POST | `/login?include_auth_token` | No | Login & get token |
| GET | `/api/bookmarks` | Token | List user bookmarks |
| POST | `/api/bookmarks` | Token | Create bookmark |
| GET | `/api/bookmarks/:id` | Token | Get bookmark |
| PUT | `/api/bookmarks/:id` | Token | Update bookmark |
| DELETE | `/api/bookmarks/:id` | Token | Delete bookmark |
| GET | `/ping` | No | Health check |

**Auth Header**: `Authentication-Token: <your_token>`

##  Sample API Requests

**Register**
```bash
curl -X POST http://127.0.0.1:5000/register \
  -H "Content-Type: application/json" \
  -d '{"email":"user@example.com","password":"password123"}'
```

**Login (get token)**
```bash
curl -X POST "http://127.0.0.1:5000/login?include_auth_token" \
  -H "Content-Type: application/json" \
  -d '{"email":"user@example.com","password":"password123"}'
```

**Create Bookmark**
```bash
curl -X POST http://127.0.0.1:5000/api/bookmarks \
  -H "Content-Type: application/json" \
  -H "Authentication-Token: YOUR_TOKEN" \
  -d '{"title":"Vue Docs","url":"https://vuejs.org","tags":"frontend"}'
```

## 🛠 Development Workflow

**Terminal 1: Backend**
```bash
cd backend
flask run
```

**Terminal 2: Frontend**
```bash
cd frontend
npm run dev
```

##  Environment Configuration

**backend/config.py** (change in production):
```python
SECRET_KEY = "dev-secret-key-change-in-production"
SECURITY_PASSWORD_SALT = "dev-password-salt-change-in-production"
```

##  Production Deployment

1. **Database**: SQLite → PostgreSQL/MySQL
2. **Backend**: Gunicorn + Nginx
3. **Frontend**: `npm run build` → Netlify/Vercel

```bash
cd frontend
npm run build
# Serve dist/ folder
```

##  Troubleshooting

| Issue | Solution |
|--------------------------|-----------------------------------------------|
| `flask db` fails | `$env:FLASK_APP="run.py"` then retry |
| White screen | F12 → Console → Check JS errors |
| CORS error | Backend running on port 5000? |
| 401 Unauthorized | Check `Authentication-Token` header |
| Vue routing fails | Verify `router.js` imports match file paths |

##  Requirements

### Backend (requirements.txt)
```
Flask==3.0.*
Flask-SQLAlchemy==3.1.*
Flask-Migrate==4.0.*
Flask-Security-Too==5.7.*
Flask-WTF==1.2.*
Flask-CORS==4.3.*
email-validator==2.1.*
```

### Frontend (package.json)
```json
"dependencies": {
  "vue": "^3.5.0",
  "vue-router": "^4.2.0",
  "axios": "^1.6.0"
}
```

## 🎓 Learning Outcomes

- Flask application factory pattern
- Flask-Security-Too token authentication
- SQLAlchemy relationships & migrations
- Vue 3 Composition API + Router
- Axios interceptors for auth headers
- Full-stack CRUD with protected APIs

##  Next Steps

- [ ] Celery + Redis for URL health checks
- [ ] Bookmark categories/folders
- [ ] Search & filtering by tags
- [ ] Import from browser
- [ ] Dark mode support

---

**Built for Application Development I & II coursework**  
*Excludes contact/task managers per requirements*  
*Last updated: Dec 2025*