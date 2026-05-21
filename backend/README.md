<<<<<<< HEAD
# N2TECH SHOP Backend API

FastAPI backend for the N2TECH SHOP e-commerce platform with MySQL database.

## Features

- User authentication with JWT tokens
- Product catalog with filtering and search
- Shopping cart management
- REST API with automatic documentation

## Prerequisites

- Python 3.9+
- MySQL 5.7+ or MariaDB
- npm (for running with concurrently)

## Setup

### 1. Create MySQL Database

```bash
# Ensure MySQL is running
mysql -u root -p

# Create database
CREATE DATABASE n2tech_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 2. Install Dependencies

From the root directory:
```bash
npm run install:all
```

Or manually:
```bash
cd backend
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
```

### 3. Initialize Database

```bash
cd backend
python init_db.py
python seed.py
```

## Running

### Option 1: Run Both Frontend and Backend

```bash
npm start
```

This will start:
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000

### Option 2: Run Backend Only

```bash
cd backend
.venv\Scripts\uvicorn main:app --reload
```

Backend will be at: http://localhost:8000

API documentation available at: http://localhost:8000/docs

## API Endpoints

### Authentication
- `POST /api/auth/register` - Create new account
- `POST /api/auth/login` - Login
- `GET /api/auth/me` - Get current user (requires auth)

### Products
- `GET /api/products` - List all products
- `GET /api/products?category=gpu` - Filter by category
- `GET /api/products?search=rtx` - Search products
- `GET /api/products/{id}` - Get product details

### Cart (Requires Authentication)
- `GET /api/cart` - Get user's cart
- `POST /api/cart` - Add to cart
- `PUT /api/cart/{item_id}` - Update cart item
- `DELETE /api/cart/{item_id}` - Remove from cart
- `DELETE /api/cart` - Clear cart

## Environment Variables

Create a `.env` file in the backend directory:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=admin
DB_NAME=n2tech_db
SECRET_KEY=your-secret-key-here
```

## Database Schema

- `users` - User accounts
- `products` - Product catalog
- `cart_items` - Shopping cart items
- `orders` - Order history (ready for implementation)

## Troubleshooting

### MySQL Connection Error
- Verify MySQL is running
- Check credentials in `.env` file
- Ensure database exists: `CREATE DATABASE n2tech_db;`

### Port Already in Use
- Frontend: `npx http-server ./ -p 3001`
- Backend: `uvicorn main:app --port 8001`

### CORS Issues
- Backend already has CORS enabled for all origins (development mode)
- Update CORS settings in `main.py` for production

## Development

### Create a new migration
```bash
# Add new model or modify existing
# Tables are auto-created on app start via SQLAlchemy
```

### Add new API endpoint
1. Create route in `routers/new_router.py`
2. Include in `main.py`: `app.include_router(new_router.router)`
3. Update frontend `api.js` to call new endpoint

## Production Deployment

For production:
1. Set `SECRET_KEY` to a strong random value
2. Update `CORS` to specific origins
3. Use a production ASGI server (gunicorn, uvicorn with workers)
4. Set up SSL/TLS certificates
5. Use environment variables for sensitive data
=======
# N2TECH SHOP Backend API

FastAPI backend for the N2TECH SHOP e-commerce platform with MySQL database.

## Features

- User authentication with JWT tokens
- Product catalog with filtering and search
- Shopping cart management
- REST API with automatic documentation

## Prerequisites

- Python 3.9+
- MySQL 5.7+ or MariaDB
- npm (for running with concurrently)

## Setup

### 1. Create MySQL Database

```bash
# Ensure MySQL is running
mysql -u root -p

# Create database
CREATE DATABASE n2tech_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 2. Install Dependencies

From the root directory:
```bash
npm run install:all
```

Or manually:
```bash
cd backend
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
```

### 3. Initialize Database

```bash
cd backend
python init_db.py
python seed.py
```

## Running

### Option 1: Run Both Frontend and Backend

```bash
npm start
```

This will start:
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000

### Option 2: Run Backend Only

```bash
cd backend
.venv\Scripts\uvicorn main:app --reload
```

Backend will be at: http://localhost:8000

API documentation available at: http://localhost:8000/docs

## API Endpoints

### Authentication
- `POST /api/auth/register` - Create new account
- `POST /api/auth/login` - Login
- `GET /api/auth/me` - Get current user (requires auth)

### Products
- `GET /api/products` - List all products
- `GET /api/products?category=gpu` - Filter by category
- `GET /api/products?search=rtx` - Search products
- `GET /api/products/{id}` - Get product details

### Cart (Requires Authentication)
- `GET /api/cart` - Get user's cart
- `POST /api/cart` - Add to cart
- `PUT /api/cart/{item_id}` - Update cart item
- `DELETE /api/cart/{item_id}` - Remove from cart
- `DELETE /api/cart` - Clear cart

## Environment Variables

Create a `.env` file in the backend directory:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=admin
DB_NAME=n2tech_db
SECRET_KEY=your-secret-key-here
```

## Database Schema

- `users` - User accounts
- `products` - Product catalog
- `cart_items` - Shopping cart items
- `orders` - Order history (ready for implementation)

## Troubleshooting

### MySQL Connection Error
- Verify MySQL is running
- Check credentials in `.env` file
- Ensure database exists: `CREATE DATABASE n2tech_db;`

### Port Already in Use
- Frontend: `npx http-server ./ -p 3001`
- Backend: `uvicorn main:app --port 8001`

### CORS Issues
- Backend already has CORS enabled for all origins (development mode)
- Update CORS settings in `main.py` for production

## Development

### Create a new migration
```bash
# Add new model or modify existing
# Tables are auto-created on app start via SQLAlchemy
```

### Add new API endpoint
1. Create route in `routers/new_router.py`
2. Include in `main.py`: `app.include_router(new_router.router)`
3. Update frontend `api.js` to call new endpoint

## Production Deployment

For production:
1. Set `SECRET_KEY` to a strong random value
2. Update `CORS` to specific origins
3. Use a production ASGI server (gunicorn, uvicorn with workers)
4. Set up SSL/TLS certificates
5. Use environment variables for sensitive data
>>>>>>> cad25c1464ccaae415f8921a4a451638d87fa508
