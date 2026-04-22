"""
Expense Tracker Flask Application - Main Entry Point
"""
import os
from app import create_app

# Create the Flask application
app = create_app()

# Change working directory to the database location
if __name__ == '__main__':
    # Ensure the instance folder exists
    try:
        os.makedirs(app.instance_path)
    except OSError:
        pass
    
    # Run the development server
    app.run(debug=True, host='127.0.0.1', port=5000)
