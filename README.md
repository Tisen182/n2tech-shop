# N2TECH SHOP - Premium PC Components E-Commerce

Full-stack e-commerce platform for PC components with modern frontend and FastAPI backend.

## 🚀 Quick Start

### Prerequisites
- **Python 3.9+** — [Download](https://www.python.org/)
- **MySQL 5.7+** — [Download](https://dev.mysql.com/downloads/mysql/)
- **Node.js 16+** — [Download](https://nodejs.org/)

### Setup (5 minutes)

```bash
# 1. Create MySQL database
mysql -u root -p
> CREATE DATABASE n2tech_db CHARACTER SET utf8mb4;

# 2. From root directory - install everything
npm run install:all

# 3. Seed products into database
npm run db:seed

# 4. Start both frontend and backend
npm start
```

**Frontend:** http://localhost:3000  
**Backend API:** http://localhost:8000  
**API Docs:** http://localhost:8000/docs

## 📁 Project Structure

```
LTW/
├── backend/                    # FastAPI server
│   ├── main.py                # Entry point
│   ├── database.py            # SQLAlchemy setup
│   ├── models.py              # ORM models
│   ├── schemas.py             # Pydantic schemas
│   ├── routers/
│   │   ├── auth.py           # Auth endpoints
│   │   ├── products.py       # Product endpoints
│   │   └── cart.py           # Cart endpoints
│   ├── seed.py               # Seed database
│   ├── init_db.py            # Initialize DB
│   ├── requirements.txt       # Python dependencies
│   ├── .env                  # Database config
│   └── README.md             # Backend docs
├── js/                        # Frontend JavaScript
│   ├── api.js                # API client
│   ├── login.js              # Auth page logic
│   ├── products.js           # Products page logic
│   ├── product-detail.js     # Product detail logic
│   ├── cart.js               # Cart logic
│   ├── home.js               # Homepage logic
│   ├── data.js               # Static fallback data
│   └── main.js               # Global utilities
├── css/                       # Stylesheets
├── images/                    # Product images
├── index.html                # Homepage
├── products.html             # Products page
├── product.html              # Product detail page
├── login.html                # Auth page
├── cart.html                 # Shopping cart
├── package.json              # NPM config
└── README.md                 # This file
```

## 🎯 Features

### Frontend
- ✅ Responsive product catalog with filters
- ✅ User authentication (register/login)
- ✅ Shopping cart with localStorage persistence
- ✅ Product search and category filtering
- ✅ Product detail pages
- ✅ Modern UI with animations

### Backend
- ✅ FastAPI REST API with automatic docs
- ✅ JWT authentication
- ✅ MySQL database with SQLAlchemy ORM
- ✅ Product management with filtering
- ✅ User cart management
- ✅ CORS enabled for frontend

### Database
- ✅ `users` table with password hashing
- ✅ `products` table with 24 pre-seeded items
- ✅ `cart_items` table with user associations
- ✅ `orders` table (ready for checkout)

## 📡 API Endpoints

### Authentication
```
POST   /api/auth/register        # Create account
POST   /api/auth/login           # Login
GET    /api/auth/me              # Get current user (auth required)
```

### Products
```
GET    /api/products             # List all
GET    /api/products?category=gpu  # Filter by category
GET    /api/products?search=rtx   # Search
GET    /api/products/{id}        # Get single product
```

### Cart (Auth Required)
```
GET    /api/cart                 # Get user cart
POST   /api/cart                 # Add item
PUT    /api/cart/{item_id}       # Update quantity
DELETE /api/cart/{item_id}       # Remove item
DELETE /api/cart                 # Clear cart
```

## 🔧 Development

### Run Backend Only
```bash
cd backend
.venv\Scripts\activate    # Windows
source .venv/bin/activate # macOS/Linux
uvicorn main:app --reload
```

### Run Frontend Only
```bash
npx http-server ./ -p 3000 -c-1
```

### Database Seeding
```bash
cd backend
python seed.py
```

### Test API
```bash
cd backend
python test_api.py
```

## 🔐 Configuration

Update `backend/.env` for different settings:

```env
DB_HOST=localhost           # MySQL host
DB_PORT=3306               # MySQL port
DB_USER=root               # MySQL user
DB_PASSWORD=admin          # MySQL password
DB_NAME=n2tech_db         # Database name
SECRET_KEY=change-me       # JWT secret (change in production)
```

## 🌐 Categories

Supported product categories:
- `gpu` - Graphics Cards
- `cpu` - Processors
- `mobo` - Motherboards
- `ram` - Memory
- `ssd` - Storage
- `cooling` - Cooling Solutions
- `psu` - Power Supplies
- `case` - PC Cases

## 📦 Dependencies

### Frontend
- HTML5, CSS3, Vanilla JavaScript
- No frameworks (pure JS)
- Fetch API for HTTP requests

### Backend
- **FastAPI** - Web framework
- **SQLAlchemy** - ORM
- **Pydantic** - Validation
- **python-jose** - JWT tokens
- **passlib** - Password hashing
- **pymysql** - MySQL driver

## 🚀 Deployment

### Production Checklist
- [ ] Change `SECRET_KEY` in `.env`
- [ ] Update CORS origins in `main.py`
- [ ] Use production database credentials
- [ ] Set up SSL/TLS
- [ ] Use production ASGI server (gunicorn)
- [ ] Enable HTTPS
- [ ] Set up database backups

### Deploy to Cloud
- **Azure App Service** - [Guide](https://docs.microsoft.com/azure/app-service/)
- **Heroku** - [Guide](https://devcenter.heroku.com/)
- **DigitalOcean** - [Guide](https://www.digitalocean.com/)

## 🐛 Troubleshooting

### MySQL Connection Error
```
ERROR: Can't connect to MySQL server
```
- Verify MySQL is running
- Check credentials in `.env`
- Ensure database exists

### Port Already in Use
```bash
# Use different ports
npx http-server ./ -p 3001          # Frontend
uvicorn main:app --port 8001        # Backend
```

### CORS Error
Backend already allows all origins. Update `main.py` for specific domains:
```python
allow_origins=["https://yourdomain.com"]
```

## 📝 License

This project is for educational purposes.

## 🤝 Contributing

Feel free to fork and submit pull requests!

## 📧 Support

Check backend `README.md` and `QUICKSTART.md` for detailed documentation.

# N2TECH SHOP - Premium PC Components E-Commerce

Full-stack e-commerce platform for PC components with modern frontend and FastAPI backend.

## 🚀 Quick Start

### Prerequisites
- **Python 3.9+** — [Download](https://www.python.org/)
- **MySQL 5.7+** — [Download](https://dev.mysql.com/downloads/mysql/)
- **Node.js 16+** — [Download](https://nodejs.org/)

### Setup (5 minutes)

```bash
# 1. Create MySQL database
mysql -u root -p
> CREATE DATABASE n2tech_db CHARACTER SET utf8mb4;

# 2. From root directory - install everything
npm run install:all

# 3. Seed products into database
npm run db:seed

# 4. Start both frontend and backend
npm start
```

**Frontend:** http://localhost:3000  
**Backend API:** http://localhost:8000  
**API Docs:** http://localhost:8000/docs

## 📁 Project Structure

```
LTW/
├── backend/                    # FastAPI server
│   ├── main.py                # Entry point
│   ├── database.py            # SQLAlchemy setup
│   ├── models.py              # ORM models
│   ├── schemas.py             # Pydantic schemas
│   ├── routers/
│   │   ├── auth.py           # Auth endpoints
│   │   ├── products.py       # Product endpoints
│   │   └── cart.py           # Cart endpoints
│   ├── seed.py               # Seed database
│   ├── init_db.py            # Initialize DB
│   ├── requirements.txt       # Python dependencies
│   ├── .env                  # Database config
│   └── README.md             # Backend docs
├── js/                        # Frontend JavaScript
│   ├── api.js                # API client
│   ├── login.js              # Auth page logic
│   ├── products.js           # Products page logic
│   ├── product-detail.js     # Product detail logic
│   ├── cart.js               # Cart logic
│   ├── home.js               # Homepage logic
│   ├── data.js               # Static fallback data
│   └── main.js               # Global utilities
├── css/                       # Stylesheets
├── images/                    # Product images
├── index.html                # Homepage
├── products.html             # Products page
├── product.html              # Product detail page
├── login.html                # Auth page
├── cart.html                 # Shopping cart
├── package.json              # NPM config
└── README.md                 # This file
```

## 🎯 Features

### Frontend
- ✅ Responsive product catalog with filters
- ✅ User authentication (register/login)
- ✅ Shopping cart with localStorage persistence
- ✅ Product search and category filtering
- ✅ Product detail pages
- ✅ Modern UI with animations

### Backend
- ✅ FastAPI REST API with automatic docs
- ✅ JWT authentication
- ✅ MySQL database with SQLAlchemy ORM
- ✅ Product management with filtering
- ✅ User cart management
- ✅ CORS enabled for frontend

### Database
- ✅ `users` table with password hashing
- ✅ `products` table with 24 pre-seeded items
- ✅ `cart_items` table with user associations
- ✅ `orders` table (ready for checkout)

## 📡 API Endpoints

### Authentication
```
POST   /api/auth/register        # Create account
POST   /api/auth/login           # Login
GET    /api/auth/me              # Get current user (auth required)
```

### Products
```
GET    /api/products             # List all
GET    /api/products?category=gpu  # Filter by category
GET    /api/products?search=rtx   # Search
GET    /api/products/{id}        # Get single product
```

### Cart (Auth Required)
```
GET    /api/cart                 # Get user cart
POST   /api/cart                 # Add item
PUT    /api/cart/{item_id}       # Update quantity
DELETE /api/cart/{item_id}       # Remove item
DELETE /api/cart                 # Clear cart
```

## 🔧 Development

### Run Backend Only
```bash
cd backend
.venv\Scripts\activate    # Windows
source .venv/bin/activate # macOS/Linux
uvicorn main:app --reload
```

### Run Frontend Only
```bash
npx http-server ./ -p 3000 -c-1
```

### Database Seeding
```bash
cd backend
python seed.py
```

### Test API
```bash
cd backend
python test_api.py
```

## 🔐 Configuration

Update `backend/.env` for different settings:

```env
DB_HOST=localhost           # MySQL host
DB_PORT=3306               # MySQL port
DB_USER=root               # MySQL user
DB_PASSWORD=admin          # MySQL password
DB_NAME=n2tech_db         # Database name
SECRET_KEY=change-me       # JWT secret (change in production)
```

## 🌐 Categories

Supported product categories:
- `gpu` - Graphics Cards
- `cpu` - Processors
- `mobo` - Motherboards
- `ram` - Memory
- `ssd` - Storage
- `cooling` - Cooling Solutions
- `psu` - Power Supplies
- `case` - PC Cases

## 📦 Dependencies

### Frontend
- HTML5, CSS3, Vanilla JavaScript
- No frameworks (pure JS)
- Fetch API for HTTP requests

### Backend
- **FastAPI** - Web framework
- **SQLAlchemy** - ORM
- **Pydantic** - Validation
- **python-jose** - JWT tokens
- **passlib** - Password hashing
- **pymysql** - MySQL driver

## 🚀 Deployment

### Production Checklist
- [ ] Change `SECRET_KEY` in `.env`
- [ ] Update CORS origins in `main.py`
- [ ] Use production database credentials
- [ ] Set up SSL/TLS
- [ ] Use production ASGI server (gunicorn)
- [ ] Enable HTTPS
- [ ] Set up database backups

### Deploy to Cloud
- **Azure App Service** - [Guide](https://docs.microsoft.com/azure/app-service/)
- **Heroku** - [Guide](https://devcenter.heroku.com/)
- **DigitalOcean** - [Guide](https://www.digitalocean.com/)

## 🐛 Troubleshooting

### MySQL Connection Error
```
ERROR: Can't connect to MySQL server
```
- Verify MySQL is running
- Check credentials in `.env`
- Ensure database exists

### Port Already in Use
```bash
# Use different ports
npx http-server ./ -p 3001          # Frontend
uvicorn main:app --port 8001        # Backend
```

### CORS Error
Backend already allows all origins. Update `main.py` for specific domains:
```python
allow_origins=["https://yourdomain.com"]
```

## 📝 License

This project is for educational purposes.

## 🤝 Contributing

Feel free to fork and submit pull requests!

## 📧 Support

Check backend `README.md` and `QUICKSTART.md` for detailed documentation.
