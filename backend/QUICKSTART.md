<<<<<<< HEAD
# N2TECH SHOP Quick Start

Get the N2TECH SHOP e-commerce backend up and running in 5 minutes.

## Prerequisites

- **Python 3.9+** — Check with `python --version`
- **MySQL 5.7+** — Download from [mysql.com](https://dev.mysql.com/downloads/mysql)
- **Node.js + npm** — Check with `npm --version`

## Step 1: Prepare MySQL

Open MySQL command line and run:

```sql
CREATE DATABASE n2tech_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

Make sure you have a user (default: `root` with password `admin`). If you're using different credentials, update `.env` file in the backend folder.

## Step 2: Install & Seed Data

From the root directory:

```bash
# Install everything
npm run install:all

# Seed database with products
npm run db:seed
```

**Windows users:** If you get permission errors, run as Administrator.

## Step 3: Start the Full Stack

```bash
npm start
```

This starts both:
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000

## Step 4: Test It Out

1. Open http://localhost:3000 in your browser
2. Use one of the demo accounts to sign in:

| Role | Email | Password |
| :--- | :--- | :--- |
| **Admin** | `admin@n2tech.com` | `admin123` |
| **Customer** | `alice@example.com` | `password123` |
| **Customer** | `bob@example.com` | `password123` |
| **Customer** | `charlie@example.com` | `password123` |

3. Browse products and add to cart
4. View API docs at http://localhost:8000/docs

## Troubleshooting

### ❌ MySQL connection error
```
Error: Can't connect to MySQL server on 'localhost'
```
**Solution:**
- Make sure MySQL is running
- Check username/password in `backend/.env`
- Verify database exists: `SHOW DATABASES;`

### ❌ "Port 8000 already in use"
```bash
# Use a different port
cd backend
uvicorn main:app --port 8001
```

Then update frontend's API base URL in `js/api.js`:
```javascript
const API_BASE_URL = "http://localhost:8001/api";
```

### ❌ Python not found
```bash
# Try explicitly
python3 -m venv .venv
# Then activate it
```

### ❌ "ModuleNotFoundError" when running
```bash
# Ensure you activated the virtual environment
# Windows:
backend\.venv\Scripts\activate
# macOS/Linux:
source backend/.venv/bin/activate
```

## Next Steps

- Update product images in `images/` folder
- Customize styling in `css/` folder
- Manage categories (GPUs, CPUs, Peripherals, etc.) in backend
- Set up production deployment

## File Structure

```
LTW/
├── backend/           ← FastAPI server
│   ├── main.py       ← App entry point
│   ├── models.py     ← Database models
│   ├── routers/      ← API routes
│   ├── .env          ← Database credentials
│   └── requirements.txt
├── js/               ← Frontend scripts
│   ├── api.js        ← API client
│   ├── login.js
│   ├── products.js
│   └── ...
├── css/              ← Stylesheets
├── images/           ← Product images
├── index.html        ← Homepage
├── products.html     ← Products page
├── login.html        ← Auth page
└── package.json      ← NPM config
```

## Common Tasks

### Add a new product
```bash
# Use API docs UI at http://localhost:8000/docs
# Or add to seed.py and re-run: npm run db:seed
```

### Change database credentials
Edit `backend/.env`:
```env
DB_USER=your_user
DB_PASSWORD=your_password
```

### Stop the servers
```bash
# Press Ctrl+C in the terminal
```

## Support

Check `backend/README.md` for detailed API documentation and advanced setup.
=======
# N2TECH SHOP Quick Start

Get the N2TECH SHOP e-commerce backend up and running in 5 minutes.

## Prerequisites

- **Python 3.9+** — Check with `python --version`
- **MySQL 5.7+** — Download from [mysql.com](https://dev.mysql.com/downloads/mysql)
- **Node.js + npm** — Check with `npm --version`

## Step 1: Prepare MySQL

Open MySQL command line and run:

```sql
CREATE DATABASE n2tech_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

Make sure you have a user (default: `root` with password `admin`). If you're using different credentials, update `.env` file in the backend folder.

## Step 2: Install & Seed Data

From the root directory:

```bash
# Install everything
npm run install:all

# Seed database with products
npm run db:seed
```

**Windows users:** If you get permission errors, run as Administrator.

## Step 3: Start the Full Stack

```bash
npm start
```

This starts both:
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000

## Step 4: Test It Out

1. Open http://localhost:3000 in your browser
2. Use one of the demo accounts to sign in:

| Role | Email | Password |
| :--- | :--- | :--- |
| **Admin** | `admin@n2tech.com` | `admin123` |
| **Customer** | `alice@example.com` | `password123` |
| **Customer** | `bob@example.com` | `password123` |
| **Customer** | `charlie@example.com` | `password123` |

3. Browse products and add to cart
4. View API docs at http://localhost:8000/docs

## Troubleshooting

### ❌ MySQL connection error
```
Error: Can't connect to MySQL server on 'localhost'
```
**Solution:**
- Make sure MySQL is running
- Check username/password in `backend/.env`
- Verify database exists: `SHOW DATABASES;`

### ❌ "Port 8000 already in use"
```bash
# Use a different port
cd backend
uvicorn main:app --port 8001
```

Then update frontend's API base URL in `js/api.js`:
```javascript
const API_BASE_URL = "http://localhost:8001/api";
```

### ❌ Python not found
```bash
# Try explicitly
python3 -m venv .venv
# Then activate it
```

### ❌ "ModuleNotFoundError" when running
```bash
# Ensure you activated the virtual environment
# Windows:
backend\.venv\Scripts\activate
# macOS/Linux:
source backend/.venv/bin/activate
```

## Next Steps

- Update product images in `images/` folder
- Customize styling in `css/` folder
- Manage categories (GPUs, CPUs, Peripherals, etc.) in backend
- Set up production deployment

## File Structure

```
LTW/
├── backend/           ← FastAPI server
│   ├── main.py       ← App entry point
│   ├── models.py     ← Database models
│   ├── routers/      ← API routes
│   ├── .env          ← Database credentials
│   └── requirements.txt
├── js/               ← Frontend scripts
│   ├── api.js        ← API client
│   ├── login.js
│   ├── products.js
│   └── ...
├── css/              ← Stylesheets
├── images/           ← Product images
├── index.html        ← Homepage
├── products.html     ← Products page
├── login.html        ← Auth page
└── package.json      ← NPM config
```

## Common Tasks

### Add a new product
```bash
# Use API docs UI at http://localhost:8000/docs
# Or add to seed.py and re-run: npm run db:seed
```

### Change database credentials
Edit `backend/.env`:
```env
DB_USER=your_user
DB_PASSWORD=your_password
```

### Stop the servers
```bash
# Press Ctrl+C in the terminal
```

## Support

Check `backend/README.md` for detailed API documentation and advanced setup.
>>>>>>> cad25c1464ccaae415f8921a4a451638d87fa508
