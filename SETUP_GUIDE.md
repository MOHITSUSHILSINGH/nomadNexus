# TravelWorld Project - Setup & Run Guide

## Prerequisites

Before running this project, make sure you have the following installed:

1. **Python 3.7+** (The project uses Python 3.13.7 based on your venv)
2. **PostgreSQL** (Database server)
3. **pip** (Python package manager)

---

## Step-by-Step Setup Instructions

### Step 1: Install PostgreSQL

1. Download and install PostgreSQL from: https://www.postgresql.org/download/windows/
2. During installation, remember the password you set for the `postgres` user
3. Make sure PostgreSQL service is running (it should start automatically)

### Step 2: Create PostgreSQL Database

1. Open **pgAdmin** (comes with PostgreSQL) or use **psql** command line
2. Create a new database named `postgres` (or use the default one)
3. Or create a new database with a different name and update settings.py accordingly

**Using psql (Command Line):**
```bash
psql -U postgres
CREATE DATABASE postgres;
\q
```

### Step 3: Activate Virtual Environment

Since you already have a virtual environment (`venv` folder), activate it:

**On Windows (PowerShell):**
```powershell
.\venv\Scripts\Activate.ps1
```

**On Windows (Command Prompt):**
```cmd
venv\Scripts\activate.bat
```

**On Linux/Mac:**
```bash
source venv/bin/activate
```

You should see `(venv)` at the beginning of your command prompt.

### Step 4: Install Python Dependencies

Install all required packages:

```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install Django==3.1.2 psycopg2-binary==2.9.9 Pillow==10.0.0
```

### Step 5: Configure Database Settings

The project is already configured to use PostgreSQL with these default settings:
- **Database Name:** `postgres`
- **User:** `postgres`
- **Password:** `postgres`
- **Host:** `localhost`

If your PostgreSQL setup is different, edit `telusko/settings.py` (around line 78-86) and update the `DATABASES` dictionary:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'your_database_name',
        'USER': 'your_username',
        'PASSWORD': 'your_password',
        'HOST': 'localhost'
    }
}
```

### Step 6: Run Database Migrations

Create and apply database migrations:

```bash
python manage.py makemigrations
python manage.py migrate
```

This will create all necessary database tables.

### Step 7: Create Superuser (Optional)

Create an admin user to access Django admin panel:

```bash
python manage.py createsuperuser
```

Follow the prompts to set username, email, and password.

### Step 8: Collect Static Files

Collect all static files (CSS, JS, images):

```bash
python manage.py collectstatic
```

Type `yes` when prompted.

### Step 9: Run the Development Server

Start the Django development server:

```bash
python manage.py runserver
```

You should see output like:
```
Starting development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.
```

### Step 10: Access the Application

Open your web browser and navigate to:
- **Homepage:** http://127.0.0.1:8000/
- **Admin Panel:** http://127.0.0.1:8000/admin/
- **Register:** http://127.0.0.1:8000/accounts/register/
- **Login:** http://127.0.0.1:8000/accounts/login/

---

## Alternative: Using SQLite (For Quick Testing)

If you want to test without PostgreSQL, you can temporarily switch to SQLite:

1. Edit `telusko/settings.py`
2. Replace the `DATABASES` section (lines 78-86) with:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
```

3. Then run migrations:
```bash
python manage.py migrate
```

**Note:** The project is designed for PostgreSQL, so some features might work better with PostgreSQL.

---

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'psycopg2'"
- **Solution:** Install psycopg2: `pip install psycopg2-binary`

### Issue: "could not connect to server"
- **Solution:** Make sure PostgreSQL service is running
- Check if PostgreSQL is listening on port 5432
- Verify database credentials in settings.py

### Issue: "password authentication failed"
- **Solution:** Update the password in `telusko/settings.py` to match your PostgreSQL password

### Issue: "database does not exist"
- **Solution:** Create the database first using pgAdmin or psql

### Issue: Static files not loading
- **Solution:** Run `python manage.py collectstatic`

---

## Quick Start (Summary)

```bash
# 1. Activate virtual environment
.\venv\Scripts\Activate.ps1

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run migrations
python manage.py makemigrations
python manage.py migrate

# 4. Create superuser (optional)
python manage.py createsuperuser

# 5. Collect static files
python manage.py collectstatic

# 6. Run server
python manage.py runserver
```

---

## Project Structure

- **Main App:** `travello/` - Handles destinations
- **Auth App:** `accounts/` - Handles login, register, logout
- **Templates:** `templates/` - HTML templates
- **Static Files:** `static/` - CSS, JS, images
- **Media Files:** `media/` - User uploaded images

---

## Need Help?

If you encounter any issues:
1. Check that PostgreSQL is running
2. Verify database credentials in `telusko/settings.py`
3. Make sure all dependencies are installed
4. Check that migrations ran successfully





