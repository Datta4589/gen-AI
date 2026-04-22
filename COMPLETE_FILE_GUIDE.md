# Complete File Structure & Usage Guide

## 📋 Complete File Listing

### Root Directory Files

#### `run.py` - START HERE
**Purpose**: Main entry point to run the application  
**How to use**: 
```bash
python run.py
```
**What it does**: Creates Flask app, initializes database, starts development server on http://127.0.0.1:5000

---

#### `config.py` - Configuration
**Purpose**: Application settings and configuration classes  
**Key settings**:
- `SECRET_KEY`: Security key for sessions
- `SQLALCHEMY_DATABASE_URI`: Database connection string
- `DEBUG`: Enable/disable debug mode

**When to modify**: For production deployment or different environments

---

#### `models.py` - Database Models
**Purpose**: Defines User and Expense database structures  
**Contains**:
- `User` class: username, email, password_hash
- `Expense` class: amount, category, description, date

**Key methods**:
- `User.set_password()`: Hash password
- `User.check_password()`: Verify password

---

#### `forms.py` - Web Forms
**Purpose**: Input validation using WTForms  
**Contains**:
- `RegisterForm`: Username, email, password validation
- `LoginForm`: Username, password validation
- `ExpenseForm`: Amount, category, description, date validation

**How it works**: Flask-WTF adds CSRF protection automatically

---

#### `__init__.py` - Package Initialization
**Purpose**: Makes root directory a Python package  
**Content**: Simple package docstring

---

#### `requirements.txt` - Dependencies
**Purpose**: Lists all Python packages needed  
**How to use**:
```bash
pip install -r requirements.txt
```
**Contains**:
- Flask 2.3.2
- Flask-SQLAlchemy 3.0.5
- Flask-Login 0.6.2
- Flask-WTF 1.1.1
- WTForms 3.0.1
- Werkzeug 2.3.6
- email-validator 2.0.0

---

### Documentation Files

#### `README.md` - Full Documentation
**Purpose**: Comprehensive project documentation  
**Includes**:
- Features overview
- Tech stack
- Installation instructions
- Usage guide
- Database models
- Configuration details
- Future enhancements

**When to read**: First-time users, reference questions

---

#### `QUICKSTART.md` - Quick Setup Guide
**Purpose**: Fast setup for experienced developers  
**Includes**:
- Step-by-step setup
- Test credentials
- Common issues
- Feature testing checklist

**When to read**: When you just need to get running

---

#### `INSTALLATION.md` - Installation & Usage Guide
**Purpose**: Detailed installation and usage instructions  
**Includes**:
- Full installation steps (Windows/Mac/Linux)
- First-time user walkthrough
- Troubleshooting guide
- Test data examples
- System requirements

**When to read**: During initial setup, troubleshooting

---

#### `PROJECT_SUMMARY.md` - Project Overview
**Purpose**: High-level project summary  
**Includes**:
- Project structure
- Features checklist
- Dependencies list
- Architecture highlights
- Testing checklist
- Status overview

**When to read**: Project overview, what's included

---

#### `CODE_DOCUMENTATION.md` - Technical Deep Dive
**Purpose**: Detailed code explanation  
**Includes**:
- Architecture patterns
- Each file explained
- Route explanations
- Security features
- Database queries
- Performance tips
- Deployment notes

**When to read**: Understanding implementation, learning Flask

---

#### `COMPLETE_FILE_GUIDE.md` - This File
**Purpose**: Navigate all files and their purposes  
**What it does**: Explains what each file does and when to use it

---

### Application Directory (`app/`)

#### `app/__init__.py` - Flask App Factory
**Purpose**: Creates and configures Flask application  
**Key function**: `create_app(config_class=DevelopmentConfig)`  
**Initializes**:
- Database (SQLAlchemy)
- User sessions (Flask-Login)
- Blueprints (routes)
- Database tables

**Important**: This is called by `run.py` to create the app

---

### Routes Directory (`app/routes/`)

#### `app/routes/__init__.py` - Routes Package
**Purpose**: Makes routes a Python package  
**Content**: Package initialization

---

#### `app/routes/auth.py` - Authentication Routes
**Purpose**: User registration, login, logout  
**Routes**:
- `GET/POST /auth/register` - Create new account
- `GET/POST /auth/login` - Log in existing user
- `GET /auth/logout` - Log out user

**How it works**:
1. Form validation
2. Password hashing
3. Database operations
4. Session management
5. Redirects

---

#### `app/routes/expenses.py` - Expense Management
**Purpose**: CRUD operations for expenses  
**Routes**:
- `GET/POST /expenses/add` - Add new expense
- `GET /expenses/` - List expenses (paginated)
- `GET/POST /expenses/edit/<id>` - Edit expense
- `POST /expenses/delete/<id>` - Delete expense

**Features**:
- User isolation (only see own expenses)
- Pagination (10 per page)
- Form validation
- Permission checks

---

#### `app/routes/main.py` - Main Routes
**Purpose**: Home page and dashboard  
**Routes**:
- `GET /` - Home page (public)
- `GET /dashboard` - Dashboard (login required)

**Dashboard shows**:
- Total expenses
- Category breakdown
- Recent expenses
- Statistics

---

### Templates Directory (`app/templates/`)

#### `base.html` - Base Template
**Purpose**: Main layout for all pages  
**Includes**:
- Navigation bar
- Flash message container
- Footer
- Bootstrap 5 CSS
- Custom CSS link

**How it works**: Other templates extend this file  
**Key blocks**:
- `{% block title %}` - Page title
- `{% block content %}` - Page content

**Navigation elements**:
- Conditional links based on login status
- User dropdown menu
- "Add Expense" button

---

#### `index.html` - Home Page
**Purpose**: Public landing page  
**Shows**:
- Hero section with features
- Call-to-action buttons
- Feature cards

**Routes to**:
- Register page (new users)
- Login page (existing users)
- Dashboard (logged-in users)

---

#### `login.html` - Login Form
**Purpose**: User login page  
**Contains**:
- Username field
- Password field
- Submit button
- Link to registration

**Validation**: 
- Username required
- Password required

**On success**: Redirects to dashboard

---

#### `register.html` - Registration Form
**Purpose**: New user registration  
**Contains**:
- Username field
- Email field
- Password field
- Confirm password field
- Submit button
- Link to login

**Validation**:
- Unique username/email
- Passwords match
- Proper email format
- Minimum password length

**On success**: Redirects to login page

---

#### `dashboard.html` - Analytics Dashboard
**Purpose**: User financial overview  
**Displays**:
- Total expenses (large card)
- Number of expenses
- Number of categories
- Category breakdown table
- Recent expenses list (5 items)
- Quick action buttons

**Data from database**:
- Aggregated totals
- Category grouping
- Recent items

---

#### `expenses.html` - Expense List
**Purpose**: View all expenses with pagination  
**Displays**:
- Total expenses summary
- Expense count
- Paginated table with:
  - Date
  - Category
  - Description
  - Amount
  - Action buttons (Edit/Delete)

**Features**:
- Sort by date (newest first)
- Pagination (10 per page)
- Edit button for each expense
- Delete button with confirmation
- Empty state message

---

#### `add_expense.html` - Add Expense Form
**Purpose**: Create new expense  
**Fields**:
- Amount (currency)
- Date (defaults to today)
- Category (dropdown)
- Description (text area)

**Validation**:
- Amount > 0
- Date required
- Category required
- Description 3-255 chars

**On success**: Redirects to expense list

---

#### `edit_expense.html` - Edit Expense Form
**Purpose**: Modify existing expense  
**Fields**: Same as add_expense.html  
**Pre-fills**: Form with current expense data  
**On success**: Updates expense and redirects to list  
**Security**: Verifies user owns the expense

---

### Static Files Directory (`app/static/css/`)

#### `style.css` - Custom Styles
**Purpose**: Bootstrap customization and additional styling  
**Includes**:
- Color variables (CSS custom properties)
- Card styles with hover effects
- Button customization
- Form styling
- Table styling
- Alert styling
- Badge styling
- Utility classes
- Responsive media queries
- Animations (fade-in)

**Key features**:
- Border-left color variants
- Shadow effects
- Smooth transitions
- Mobile-first responsive design

---

### Database Files

#### `instance/expenses.db` - SQLite Database
**Purpose**: Stores all application data  
**Created**: Automatically on first run  
**Tables**:
- `users` - User accounts
- `expenses` - User expenses

**What it contains**:
- All user registration data
- All expense records
- Timestamps

**Location**: `instance/expenses.db`

**Do not modify directly**: Use the application instead

---

## 🗺️ Navigation Guide

### When you need to...

#### **Change how forms work**
→ Edit `forms.py`

#### **Add a new database field**
→ Edit `models.py`

#### **Change app behavior/configuration**
→ Edit `config.py`

#### **Add new pages or features**
→ Add routes to files in `app/routes/`
→ Create templates in `app/templates/`

#### **Fix styling issues**
→ Edit `app/static/css/style.css`

#### **Fix the application startup**
→ Check `app/__init__.py`

#### **Add/remove dependencies**
→ Update `requirements.txt` and run `pip install -r requirements.txt`

#### **Understand how everything connects**
→ Read `CODE_DOCUMENTATION.md`

---

## 📊 Data Flow

### User Registration Flow
```
register.html (form input)
    ↓
POST /auth/register
    ↓
forms.py: RegisterForm.validate()
    ↓
models.py: Create User, hash password
    ↓
expenses.db: Save to users table
    ↓
Redirect to login.html
```

### Add Expense Flow
```
add_expense.html (form input)
    ↓
POST /expenses/add
    ↓
forms.py: ExpenseForm.validate()
    ↓
models.py: Create Expense with user_id
    ↓
expenses.db: Save to expenses table
    ↓
Redirect to expenses.html (list)
```

### Dashboard Flow
```
GET /dashboard (requires login)
    ↓
main.py: dashboard() function
    ↓
models.py: Query expenses by user_id
    ↓
database: Aggregate and group data
    ↓
dashboard.html: Render with data
    ↓
Show to user in browser
```

---

## 🔄 Common Tasks

### Add a new expense category
1. Edit `forms.py`
2. Find `CATEGORIES` list
3. Add new tuple: `('Category', 'Category')`
4. Save and restart app

### Change page styling
1. Edit `app/static/css/style.css`
2. Add or modify CSS rules
3. Refresh browser (F5)

### Add a new field to expenses
1. Edit `models.py`
2. Add field to `Expense` class
3. Delete `instance/expenses.db` (or use migrations)
4. Restart app

### Add a new page
1. Create template in `app/templates/`
2. Add route in appropriate file in `app/routes/`
3. Update navigation in `base.html`

---

## 📝 File Size Reference

- `models.py` - ~50 lines
- `forms.py` - ~70 lines
- `config.py` - ~20 lines
- `run.py` - ~15 lines
- `app/__init__.py` - ~45 lines
- `auth.py` - ~60 lines
- `expenses.py` - ~100 lines
- `main.py` - ~50 lines
- `base.html` - ~75 lines
- `style.css` - ~300 lines
- Each page template - ~40-80 lines

**Total**: ~2000+ lines of production-ready code

---

## 🚀 Quick Reference

### To start the app
```bash
python run.py
```

### To install packages
```bash
pip install -r requirements.txt
```

### To reset database
```bash
# Stop the app (Ctrl+C)
# Delete instance/expenses.db
python run.py
```

### To add a new route
1. Create function in `app/routes/` file
2. Decorate with `@blueprint_name.route('/path')`
3. Create template if needed
4. Add link in `base.html` if needed

### To debug
1. Check console output for error messages
2. Look at browser console (F12)
3. Check `expenses.db` if data seems wrong
4. Review `CODE_DOCUMENTATION.md` for details

---

## ✅ Checklist Before Using

- [ ] Installed Python 3.7+
- [ ] Created virtual environment
- [ ] Activated virtual environment
- [ ] Ran `pip install -r requirements.txt`
- [ ] Can run `python run.py` without errors
- [ ] Can access http://127.0.0.1:5000
- [ ] Can register a new account
- [ ] Can log in
- [ ] Can add an expense
- [ ] Can view expenses

---

**Happy coding! 🎉**

For questions, refer to the specific documentation files or check `CODE_DOCUMENTATION.md` for technical details.
