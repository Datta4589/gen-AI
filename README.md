# Expense Tracker - Flask Web Application

A complete Flask-based expense tracking web application with user authentication, expense management, and financial analytics.

## Features

- **User Authentication**
  - User registration with email validation
  - Secure login/logout
  - Password hashing using Werkzeug security
  
- **Expense Management**
  - Add, edit, and delete expenses
  - Categorize expenses (Food, Transport, Entertainment, Shopping, Bills, Healthcare, Education, Other)
  - Add descriptions and dates to expenses
  - View expenses with pagination (10 items per page)

- **Dashboard**
  - Total expenses summary
  - Category-wise expense breakdown
  - Recent expense tracking
  - Quick statistics

- **User Interface**
  - Responsive Bootstrap 5 design
  - Clean and intuitive navigation
  - Flash messages for user actions
  - Form validation with error messages
  - Mobile-friendly layout

## Tech Stack

- **Backend**: Flask 2.3.2
- **Database**: SQLite with SQLAlchemy ORM
- **Frontend**: HTML5, CSS3, Bootstrap 5, Jinja2 templating
- **Authentication**: Flask-Login
- **Forms**: Flask-WTF with WTForms validation
- **Password Security**: Werkzeug utilities

## Project Structure

```
expense_tracker/
├── __init__.py                 # Package initialization
├── models.py                   # Database models (User, Expense)
├── forms.py                    # WTForms definitions
├── config.py                   # Configuration settings
├── run.py                      # Application entry point
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── app/
│   ├── __init__.py            # Flask app factory
│   ├── routes/
│   │   ├── __init__.py        # Routes package
│   │   ├── auth.py            # Authentication routes
│   │   ├── main.py            # Home and dashboard routes
│   │   └── expenses.py        # Expense management routes
│   ├── templates/
│   │   ├── base.html          # Base template with navbar
│   │   ├── index.html         # Home page
│   │   ├── login.html         # Login page
│   │   ├── register.html      # Registration page
│   │   ├── dashboard.html     # Dashboard with analytics
│   │   ├── expenses.html      # Expense list with pagination
│   │   ├── add_expense.html   # Add expense form
│   │   └── edit_expense.html  # Edit expense form
│   └── static/
│       └── css/
│           └── style.css      # Custom styles
└── expenses.db                # SQLite database (created at runtime)
```

## Installation and Setup

### 1. Clone or Download the Project
```bash
cd expense_tracker
```

### 2. Create a Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Application
```bash
python run.py
```

The application will start at: **http://127.0.0.1:5000/**

## Usage

### 1. Register a New Account
- Navigate to the home page
- Click "Get Started" or "Register"
- Fill in username, email, password
- Submit the registration form

### 2. Login
- Use your registered credentials to login
- You'll be redirected to the dashboard

### 3. Add an Expense
- Click "Add Expense" in the navbar
- Fill in:
  - Amount (required, must be > 0)
  - Category (select from dropdown)
  - Description (3-255 characters)
  - Date (defaults to today)
- Click "Save Expense"

### 4. View Expenses
- Click "My Expenses" to see all expenses
- View total expenses and count
- Browse through paginated list
- Edit or delete expenses as needed

### 5. View Dashboard
- Click "Dashboard" to see analytics
- View total expenses summary
- See category-wise breakdown
- Check recent expenses

### 6. Logout
- Click on your username in navbar
- Select "Logout"

## Database Models

### User Model
```
- id: Integer (Primary Key)
- username: String (Unique, Required)
- email: String (Unique, Required)
- password_hash: String (Required)
- created_at: DateTime
- expenses: Relationship (One-to-Many)
```

### Expense Model
```
- id: Integer (Primary Key)
- amount: Float (Required, > 0)
- category: String (Required)
- description: String (3-255 chars)
- date: Date (Required)
- created_at: DateTime
- user_id: Integer (Foreign Key to User)
```

## Form Validation

### Registration Form
- Username: 3-64 characters, must be unique
- Email: Valid email format, must be unique
- Password: Minimum 6 characters
- Confirm Password: Must match password

### Login Form
- Username: Required
- Password: Required

### Expense Form
- Amount: Required, must be > 0
- Category: Required (8 options)
- Description: Required, 3-255 characters
- Date: Required

## Features Explanation

### Authentication Security
- Passwords are hashed using Werkzeug's `generate_password_hash`
- Passwords are verified using `check_password_hash`
- Sessions are managed by Flask-Login
- Login is required for expense management

### Blueprints
The application uses Flask Blueprints for organized routing:
- `auth_bp`: Authentication routes (register, login, logout)
- `expenses_bp`: Expense management routes (add, list, edit, delete)
- `main_bp`: Home and dashboard routes

### Pagination
- Expenses are paginated (10 per page)
- Uses Flask-SQLAlchemy's built-in pagination
- Includes navigation controls

### Flash Messages
- Feedback on all user actions
- Different alert styles for success, danger, info categories
- Dismissible alerts

## Configuration

Edit `config.py` to change settings:

```python
# Development
DEBUG = True
SECRET_KEY = 'your-secret-key'

# Database
SQLALCHEMY_DATABASE_URI = 'sqlite:///expenses.db'
```

**Important**: Change `SECRET_KEY` in production to a secure random string.

## Troubleshooting

### Database Issues
If you encounter database errors:
1. Delete `expenses.db` file
2. Run `python run.py` again
3. The database will be recreated automatically

### Port Already in Use
If port 5000 is in use, edit `run.py`:
```python
app.run(debug=True, host='127.0.0.1', port=5001)
```

### Module Import Errors
Ensure all packages are installed:
```bash
pip install -r requirements.txt
```

## Future Enhancements

- Export expenses to CSV/PDF
- Monthly/yearly reports
- Budget limits with alerts
- Multiple currencies support
- Data visualization with charts
- Email notifications
- Import from other trackers
- Mobile app

## License

This project is open source and available under the MIT License.

## Support

For issues or questions, refer to the Flask documentation:
- Flask: https://flask.palletsprojects.com/
- SQLAlchemy: https://www.sqlalchemy.org/
- Flask-Login: https://flask-login.readthedocs.io/
- WTForms: https://wtforms.readthedocs.io/

---

**Created**: 2024
**Version**: 1.0.0
