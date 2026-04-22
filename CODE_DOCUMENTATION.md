# Code Documentation - Expense Tracker

## Overview

This document explains the architecture, design patterns, and implementation details of the Expense Tracker application.

---

## Architecture Pattern

The application uses **Flask Application Factory Pattern** with **Blueprints**:

```
Request
  ↓
URL routing (Blueprints)
  ↓
Route handler (in auth.py, expenses.py, or main.py)
  ↓
Form validation (forms.py)
  ↓
Database operations (models.py)
  ↓
Template rendering (Jinja2)
  ↓
Response (HTML to browser)
```

---

## Core Files Explanation

### 1. `config.py` - Configuration Management

```python
class Config:
    SECRET_KEY = 'your-secret-key'
    SQLALCHEMY_DATABASE_URI = 'sqlite:///expenses.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
```

**Purpose**: Centralized configuration that can be extended for different environments (Dev, Prod, Testing)

---

### 2. `models.py` - Database Models

#### User Model
```python
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True)
    email = db.Column(db.String(120), unique=True)
    password_hash = db.Column(db.String(255))
    expenses = db.relationship('Expense', cascade='all, delete-orphan')
```

**Key Features**:
- Inherits `UserMixin` from Flask-Login (provides login functionality)
- `username` and `email` are unique (prevents duplicates)
- `cascade='all, delete-orphan'` ensures expenses are deleted when user is deleted

#### Expense Model
```python
class Expense(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    amount = db.Column(db.Float)
    category = db.Column(db.String(50))
    description = db.Column(db.String(255))
    date = db.Column(db.Date)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
```

**Key Features**:
- Foreign key `user_id` links each expense to a user
- Ensures data isolation between users
- Default date is today (`datetime.utcnow`)

---

### 3. `forms.py` - Form Definitions

#### RegisterForm
```python
class RegisterForm(FlaskForm):
    username = StringField('Username', validators=[
        DataRequired(),
        Length(min=3, max=64)
    ])
    email = StringField('Email', validators=[
        DataRequired(),
        Email()
    ])
```

**Validation Features**:
- `DataRequired()`: Field cannot be empty
- `Email()`: Must be valid email format
- `Length()`: Checks string length
- `validate_username()`: Custom validator to check uniqueness

**Purpose**: Ensures data quality before saving to database

#### ExpenseForm
```python
amount = FloatField('Amount', validators=[
    DataRequired(),
    NumberRange(min=0.01)
])
```

**Purpose**: Validates expense data with proper type checking

---

### 4. `app/__init__.py` - Application Factory

```python
def create_app(config_class=DevelopmentConfig):
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    db.init_app(app)
    login_manager.init_app(app)
    
    with app.app_context():
        db.create_all()  # Create tables
    
    # Register blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(expenses_bp)
    app.register_blueprint(main_bp)
    
    return app
```

**Purpose**:
- Creates Flask app with proper initialization
- Initializes extensions (SQLAlchemy, Flask-Login)
- Creates database tables
- Registers blueprints (modular routes)

**Benefits**:
- Easy testing with different configurations
- Multiple app instances can coexist
- Clean separation of concerns

---

## Routes Explanation

### 5. `app/routes/auth.py` - Authentication

#### Register Route
```python
@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        user = User(username=form.username.data, 
                   email=form.email.data)
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        return redirect(url_for('auth.login'))
    return render_template('register.html', form=form)
```

**Flow**:
1. GET request: Display registration form
2. POST request: Validate form data
3. Create User object with hashed password
4. Save to database
5. Redirect to login page

#### Login Route
```python
@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(
            username=form.username.data
        ).first()
        if user and user.check_password(form.password.data):
            login_user(user)  # Creates session
            return redirect(url_for('main.dashboard'))
```

**Flow**:
1. GET: Display login form
2. POST: Find user by username
3. Verify password hash
4. Create session (Flask-Login)
5. Redirect to dashboard

#### Logout Route
```python
@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()  # Clears session
    return redirect(url_for('main.index'))
```

**Key**: `@login_required` decorator prevents unauthorized access

---

### 6. `app/routes/expenses.py` - Expense Management

#### Add Expense
```python
@expenses_bp.route('/add', methods=['GET', 'POST'])
@login_required
def add_expense():
    form = ExpenseForm()
    if form.validate_on_submit():
        expense = Expense(
            amount=form.amount.data,
            category=form.category.data,
            user_id=current_user.id  # Ensures user isolation
        )
        db.session.add(expense)
        db.session.commit()
        flash('Expense added!', 'success')
        return redirect(url_for('expenses.list_expenses'))
```

**Features**:
- Only logged-in users can access (`@login_required`)
- `current_user.id` automatically associates expense with user
- Flash message provides feedback
- Database transaction is committed

#### List Expenses with Pagination
```python
@expenses_bp.route('/', methods=['GET'])
@login_required
def list_expenses():
    page = request.args.get('page', 1, type=int)
    pagination = current_user.expenses.order_by(
        Expense.date.desc()
    ).paginate(page=page, per_page=10)
    
    expenses = pagination.items
    return render_template('expenses.html', 
                         expenses=expenses,
                         pagination=pagination)
```

**Features**:
- `current_user.expenses` filters by logged-in user
- `order_by(Expense.date.desc())` shows newest first
- `paginate()` splits results into pages
- `per_page=10` limits to 10 items per page

#### Edit Expense
```python
@expenses_bp.route('/edit/<int:expense_id>', methods=['GET', 'POST'])
@login_required
def edit_expense(expense_id):
    expense = Expense.query.get_or_404(expense_id)
    
    # Security check: ensure user owns this expense
    if expense.user_id != current_user.id:
        flash('Permission denied', 'danger')
        return redirect(url_for('expenses.list_expenses'))
    
    # Update logic...
```

**Security**:
- Verifies that logged-in user owns the expense
- `get_or_404()` returns 404 if not found
- Prevents user from editing other users' expenses

#### Delete Expense
```python
@expenses_bp.route('/delete/<int:expense_id>', methods=['POST'])
@login_required
def delete_expense(expense_id):
    expense = Expense.query.get_or_404(expense_id)
    
    if expense.user_id != current_user.id:
        flash('Permission denied', 'danger')
        return redirect(url_for('expenses.list_expenses'))
    
    db.session.delete(expense)
    db.session.commit()
    flash('Expense deleted!', 'success')
```

**Features**:
- Only POST method (safer for deletion)
- Permission verification
- Flash message confirmation

---

### 7. `app/routes/main.py` - Dashboard

```python
@main_bp.route('/dashboard')
@login_required
def dashboard():
    # Total expenses for user
    total = db.session.query(
        func.sum(Expense.amount)
    ).filter(Expense.user_id == current_user.id).scalar()
    
    # Category breakdown
    category_summary = db.session.query(
        Expense.category,
        func.sum(Expense.amount).label('total'),
        func.count(Expense.id).label('count')
    ).filter(Expense.user_id == current_user.id).group_by(
        Expense.category
    ).all()
    
    return render_template('dashboard.html',
                         total_expenses=total,
                         category_summary=category_summary)
```

**Database Operations**:
- `func.sum()`: Calculates total amount
- `func.count()`: Counts number of expenses
- `.group_by()`: Groups by category
- `.filter()`: Only user's expenses
- `.scalar()`: Returns single value (or None)

---

## Template Rendering

### 8. `base.html` - Base Template

```html
<!DOCTYPE html>
<html>
<head>
    <title>{% block title %}{% endblock %}</title>
</head>
<body>
    <nav class="navbar">
        {% if current_user.is_authenticated %}
            <a href="{{ url_for('main.dashboard') }}">Dashboard</a>
        {% else %}
            <a href="{{ url_for('auth.login') }}">Login</a>
        {% endif %}
    </nav>
    
    <main>
        {% with messages = get_flashed_messages() %}
            {% for message in messages %}
                <div class="alert">{{ message }}</div>
            {% endfor %}
        {% endwith %}
        
        {% block content %}{% endblock %}
    </main>
</body>
</html>
```

**Jinja2 Features**:
- `{% block %}` - Defines sections child templates can override
- `{% if %}` - Conditional rendering
- `{{ }}` - Variable interpolation
- `url_for()` - Generates URLs by function name
- `current_user` - Flask-Login provides logged-in user
- `get_flashed_messages()` - Retrieves flash messages

### 9. Child Templates (login.html, expenses.html, etc.)

```html
{% extends "base.html" %}

{% block title %}Login - Expense Tracker{% endblock %}

{% block content %}
    <form method="POST">
        {{ form.hidden_tag() }}
        
        {{ form.username.label }}
        {{ form.username(class="form-control") }}
        
        {% if form.username.errors %}
            <div class="error">
                {% for error in form.username.errors %}
                    {{ error }}
                {% endfor %}
            </div>
        {% endif %}
        
        {{ form.submit() }}
    </form>
{% endblock %}
```

**Features**:
- `{% extends %}` - Inherits from base.html
- `{{ form.hidden_tag() }}` - CSRF token
- Form fields render as HTML
- Error messages display conditionally

---

## Security Features

### 1. Password Hashing
```python
# In User model
def set_password(self, password):
    self.password_hash = generate_password_hash(password)

def check_password(self, password):
    return check_password_hash(self.password_hash, password)
```

**Never stored as plain text**: Uses Werkzeug's salted hashing

### 2. CSRF Protection
```html
<form method="POST">
    {{ form.hidden_tag() }}  <!-- CSRF token -->
    ...
</form>
```

**Prevents**: Cross-site request forgery attacks

### 3. User Isolation
```python
# Every expense query filters by user
expense = current_user.expenses.first()
# Instead of: Expense.query.first()
```

**Prevents**: Accessing other users' data

### 4. Access Control
```python
@login_required  # Only logged-in users
def add_expense():
    pass
```

**Prevents**: Unauthorized access to protected routes

### 5. Data Validation
```python
amount = FloatField('Amount', validators=[
    DataRequired(),
    NumberRange(min=0.01)
])
```

**Prevents**: Invalid or malicious data entering database

---

## Database Queries Explained

### Simple Queries
```python
# Get a single user
user = User.query.filter_by(username='john').first()

# Get all expenses for user
expenses = Expense.query.filter_by(user_id=1).all()

# Get expenses ordered by date
expenses = current_user.expenses.order_by(
    Expense.date.desc()
).all()
```

### Aggregation Queries
```python
# Sum all amounts
total = db.session.query(
    func.sum(Expense.amount)
).filter(Expense.user_id == user_id).scalar()

# Count by category
summary = db.session.query(
    Expense.category,
    func.count(Expense.id).label('count')
).group_by(Expense.category).all()
```

### Pagination
```python
# Get page 2 with 10 items per page
page = Expense.query.paginate(page=2, per_page=10)
items = page.items
has_next = page.has_next
```

---

## Error Handling

### Database Errors
```python
try:
    db.session.commit()
except IntegrityError:
    flash('This email is already registered', 'danger')
```

### Not Found Errors
```python
@app.route('/expense/<int:id>')
def view_expense(id):
    expense = Expense.query.get_or_404(id)
    # Returns 404 if not found
```

### Validation Errors
```python
if form.validate_on_submit():
    # Process
else:
    # Errors available in form.errors
    for field, messages in form.errors.items():
        for message in messages:
            flash(message, 'danger')
```

---

## Performance Considerations

### Database Indexing
```python
username = db.Column(db.String(64), unique=True, index=True)
email = db.Column(db.String(120), unique=True, index=True)
user_id = db.Column(db.Integer, db.ForeignKey('users.id'), index=True)
```

**Purpose**: Speeds up lookups and filtering

### Lazy Loading
```python
# Doesn't load expenses until accessed
user = User.query.first()
expenses = user.expenses  # Loads now (separate query)

# Or use eager loading
user = User.query.options(
    joinedload('expenses')
).first()
```

### Pagination
```python
# Only load 10 items at a time
pagination = expenses.paginate(page=1, per_page=10)
```

**Purpose**: Reduces memory usage and response time

---

## Testing the Application

### Test Registration
```
POST /auth/register
- username: testuser
- email: test@example.com
- password: test123
```

### Test Login
```
POST /auth/login
- username: testuser
- password: test123
```

### Test Add Expense
```
POST /expenses/add
- amount: 50.00
- category: Food
- description: Lunch
- date: 2024-04-21
```

---

## Deployment Considerations

### Development Server (Current)
```python
app.run(debug=True)  # Auto-reload, error messages
```

### Production Server
```bash
gunicorn -w 4 -b 0.0.0.0:5000 run:app
```

### Environment Variables
```python
SECRET_KEY = os.environ.get('SECRET_KEY')
DATABASE_URL = os.environ.get('DATABASE_URL')
```

### Database Migration
For production, use Alembic:
```bash
pip install Flask-Migrate
flask db migrate
flask db upgrade
```

---

## Summary

The Expense Tracker demonstrates:
- ✅ Flask application factory pattern
- ✅ SQLAlchemy ORM usage
- ✅ Form validation with WTForms
- ✅ User authentication with Flask-Login
- ✅ Database relationships and constraints
- ✅ Template inheritance with Jinja2
- ✅ Security best practices
- ✅ Pagination and performance optimization
- ✅ Error handling
- ✅ Blueprint-based modular architecture

This provides a solid foundation for building more complex Flask applications.
