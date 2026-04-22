from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from datetime import datetime

expenses_bp = Blueprint('expenses', __name__)

@expenses_bp.route('/')
def view_expenses():
    from app import Expense, db
    try:
        expenses = Expense.query.order_by(Expense.date.desc()).all()
        total = sum(e.amount for e in expenses) if expenses else 0
        
        categories = {}
        for expense in expenses:
            categories[expense.category] = categories.get(expense.category, 0) + expense.amount
        
        print(f"Found {len(expenses)} expenses")  # Debug log
        return render_template('index.html', expenses=expenses, total=total, categories=categories)
    except Exception as e:
        print(f"Error in view_expenses: {str(e)}")  # Debug log
        flash(f'Error loading expenses: {str(e)}', 'error')
        return render_template('index.html', expenses=[], total=0, categories={})

@expenses_bp.route('/add', methods=['GET', 'POST'])
def add_expense():
    from app import db, Expense
    if request.method == 'POST':
        description = request.form.get('description')
        amount = request.form.get('amount')
        category = request.form.get('category')
        
        print(f"Adding expense: {description}, ${amount}, {category}")  # Debug log
        
        if not description or not amount or not category:
            flash('All fields are required!', 'error')
            return redirect(url_for('expenses.add_expense'))
        
        try:
            amount = float(amount)
            if amount <= 0:
                flash('Amount must be positive!', 'error')
                return redirect(url_for('expenses.add_expense'))
            
            # Explicitly set date to ensure persistence
            expense = Expense(description=description, amount=amount, category=category, date=datetime.utcnow())
            db.session.add(expense)
            db.session.commit()
            print(f"Expense added successfully with ID: {expense.id}")  # Debug log
            flash('Expense added successfully!', 'success')
            return redirect(url_for('expenses.view_expenses'))
        except ValueError as ve:
            print(f"ValueError: {ve}")  # Debug log
            flash('Invalid amount!', 'error')
        except Exception as e:
            print(f"Error adding expense: {str(e)}")  # Debug log
            db.session.rollback()
            flash(f'Error adding expense: {str(e)}', 'error')
    
    return render_template('add.html')

@expenses_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_expense(id):
    from app import db, Expense
    try:
        expense = Expense.query.get_or_404(id)
        print(f"Editing expense ID: {id}")  # Debug log
        
        if request.method == 'POST':
            expense.description = request.form.get('description')
            expense.amount = float(request.form.get('amount'))
            expense.category = request.form.get('category')
            expense.date = datetime.fromisoformat(request.form.get('date'))
            
            db.session.commit()
            print(f"Expense {id} updated successfully")  # Debug log
            flash('Expense updated successfully!', 'success')
            return redirect(url_for('expenses.view_expenses'))
        
        return render_template('edit.html', expense=expense)
    except Exception as e:
        print(f"Error editing expense: {str(e)}")  # Debug log
        flash(f'Error: {str(e)}', 'error')
        return redirect(url_for('expenses.view_expenses'))

@expenses_bp.route('/delete/<int:id>')
def delete_expense(id):
    from app import db, Expense
    try:
        expense = Expense.query.get_or_404(id)
        print(f"Deleting expense ID: {id}")  # Debug log
        db.session.delete(expense)
        db.session.commit()
        print(f"Expense {id} deleted successfully")  # Debug log
        flash('Expense deleted successfully!', 'success')
    except Exception as e:
        print(f"Error deleting expense: {str(e)}")  # Debug log
        db.session.rollback()
        flash(f'Error deleting expense: {str(e)}', 'error')
    
    return redirect(url_for('expenses.view_expenses'))
