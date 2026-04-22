# Quick Start Guide

## Step-by-Step Setup Instructions

### For Windows:

1. **Open Command Prompt or PowerShell**
   ```
   Navigate to the project folder
   ```

2. **Create Virtual Environment**
   ```
   python -m venv venv
   ```

3. **Activate Virtual Environment**
   ```
   venv\Scripts\activate
   ```

4. **Install Dependencies**
   ```
   pip install -r requirements.txt
   ```

5. **Run the Application**
   ```
   python run.py
   ```

6. **Access the Application**
   - Open your browser
   - Go to: http://127.0.0.1:5000/

### For macOS/Linux:

1. **Open Terminal**
   ```
   Navigate to the project folder
   ```

2. **Create Virtual Environment**
   ```
   python3 -m venv venv
   ```

3. **Activate Virtual Environment**
   ```
   source venv/bin/activate
   ```

4. **Install Dependencies**
   ```
   pip install -r requirements.txt
   ```

5. **Run the Application**
   ```
   python run.py
   ```

6. **Access the Application**
   - Open your browser
   - Go to: http://127.0.0.1:5000/

## Test Credentials

After creating the first account:
- **Username**: testuser
- **Email**: test@example.com
- **Password**: test123456

## Key Features to Test

1. **User Registration**
   - Try registering with a new account
   - Verify email validation works

2. **User Login**
   - Login with created credentials
   - Verify session management

3. **Add Expense**
   - Add expenses with different categories
   - Verify date, amount, and description

4. **View Expenses**
   - Check paginated list
   - Verify total calculations

5. **Edit Expense**
   - Modify an expense
   - Verify changes are saved

6. **Delete Expense**
   - Remove an expense
   - Verify removal from list

7. **Dashboard**
   - Check total expenses calculation
   - View category-wise breakdown
   - See recent expenses

## Deactivating Virtual Environment

When you're done:
```
deactivate
```

## Common Issues & Solutions

### Issue: "Module not found" error
**Solution**: 
- Ensure virtual environment is activated
- Run: `pip install -r requirements.txt`

### Issue: Port 5000 already in use
**Solution**: 
- Edit `run.py` and change port to 5001 or another port
- Or kill the process using port 5000

### Issue: Database errors
**Solution**:
- Delete `expenses.db` file
- Restart the application

## Production Deployment

For production use:
1. Change `DEBUG = False` in `config.py`
2. Set a strong `SECRET_KEY`
3. Use a production WSGI server (Gunicorn, uWSGI)
4. Configure a proper database (PostgreSQL recommended)
5. Set up HTTPS/SSL

## Stopping the Application

Press `Ctrl+C` in the terminal where the application is running.
