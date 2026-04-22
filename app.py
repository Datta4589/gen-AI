from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os

db = SQLAlchemy()

# Models
class Expense(db.Model):
    __tablename__ = 'expense'
    id = db.Column(db.Integer, primary_key=True)
    description = db.Column(db.String(100), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    category = db.Column(db.String(50), nullable=False)
    date = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f'<Expense {self.description} - ${self.amount}>'

def create_app():
    app = Flask(__name__)
    
    # Ensure instance folder exists
    os.makedirs(app.instance_path, exist_ok=True)
    
    # Use instance path for SQLite file
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(app.instance_path, 'expenses.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = 'your-secret-key-change-this'
    
    # Initialize database with app
    db.init_app(app)
    
    # Register blueprints before creating tables
    from routes import expenses_bp
    app.register_blueprint(expenses_bp)
    
    # Create tables within app context
    with app.app_context():
        db.create_all()
        print("Database initialized successfully at:", app.config['SQLALCHEMY_DATABASE_URI'])
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
