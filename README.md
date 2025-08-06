# Car Sales Shop - Flask Application

A simple Flask web application for managing car sales, customers, and sales records using PostgreSQL as the database.

## Features

- Customer management (add, list customers)
- Sales tracking (add, list sales)
- PostgreSQL database with SQLAlchemy ORM
- Flask-Migrate for database migrations
- Flask-WTF for form handling
- Responsive Bootstrap UI
- Modular structure using Flask Blueprints

## Requirements

- Python 3.7+
- PostgreSQL database
- Virtual environment (recommended)

## Installation & Setup

### 1. Clone/Download the project
```bash
cd c:\work\car_website
```

### 2. Create and activate virtual environment
```bash
python -m venv venv
venv\Scripts\activate  # On Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Database Setup

#### Install PostgreSQL
- Download and install PostgreSQL from https://www.postgresql.org/download/
- Create a new database named `car_sales_db`

#### Using PostgreSQL Command Line:
```sql
CREATE DATABASE car_sales_db;
CREATE USER your_username WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE car_sales_db TO your_username;
```

### 5. Environment Configuration
Create a `.env` file in the project root (already provided) and update the database URL:
```
DATABASE_URL=postgresql://your_username:your_password@localhost:5432/car_sales_db
SECRET_KEY=your-secret-key-here
```

### 6. Initialize Database
```bash
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

### 7. Run the Application
```bash
python app.py
```

The application will be available at `http://localhost:5000`

## Project Structure

```
car_website/
├── app/
│   ├── __init__.py          # Application factory
│   ├── models.py            # Database models
│   ├── forms.py             # WTForms forms
│   ├── main/                # Main blueprint
│   │   ├── __init__.py
│   │   └── routes.py
│   ├── customers/           # Customers blueprint
│   │   ├── __init__.py
│   │   └── routes.py
│   ├── sales/               # Sales blueprint
│   │   ├── __init__.py
│   │   └── routes.py
│   └── templates/           # Jinja2 templates
│       ├── base.html
│       ├── index.html
│       ├── customers/
│       │   ├── list.html
│       │   └── add.html
│       └── sales/
│           ├── list.html
│           └── add.html
├── migrations/              # Database migrations
├── app.py                   # Application entry point
├── config.py                # Configuration settings
├── requirements.txt         # Python dependencies
├── .env                     # Environment variables
└── README.md               # This file
```

## API Endpoints

- `/` - Home page
- `/customers/` - List all customers
- `/customers/add` - Add new customer
- `/sales/` - List all sales
- `/sales/add` - Add new sale

## Database Models

### Customer
- id (Primary Key)
- name (String, required)
- email (String, required, unique)
- phone (String, required)

### Sale
- id (Primary Key)
- car_model (String, required)
- price (Decimal, required)
- sale_date (DateTime, required)
- customer_id (Foreign Key to Customer)

## Usage

1. **Start by adding customers**: Navigate to "Customers" and click "Add New Customer"
2. **Record sales**: Go to "Sales" and click "Add New Sale". You'll need existing customers to link sales to.
3. **View data**: Use the list pages to view all customers and sales

## Development

### Adding New Features
- Models: Add to `app/models.py`
- Forms: Add to `app/forms.py`
- Routes: Add to appropriate blueprint in `app/[blueprint]/routes.py`
- Templates: Add to `app/templates/[section]/`

### Database Changes
```bash
flask db migrate -m "Description of changes"
flask db upgrade
```

## Production Deployment

1. Set `FLASK_ENV=production` in `.env`
2. Use a proper WSGI server like Gunicorn
3. Configure proper PostgreSQL connection for production
4. Set a secure `SECRET_KEY`
5. Use environment variables for sensitive configuration

## Troubleshooting

- **Database connection errors**: Check your PostgreSQL installation and connection string
- **Import errors**: Ensure all dependencies are installed and virtual environment is activated
- **Template not found**: Check template file paths and names
- **Form validation errors**: Check form field names match model attributes
