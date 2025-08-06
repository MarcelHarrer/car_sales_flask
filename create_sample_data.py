"""
Sample data script for the Car Sales application.
Run this script to populate the database with sample data.
"""

from app import create_app, db
from app.models import Customer, Sale
from datetime import datetime, date

def create_sample_data():
    app = create_app()
    
    with app.app_context():
        # Create all tables
        db.create_all()
        
        # Check if data already exists
        if Customer.query.first():
            print("Sample data already exists!")
            return
        
        # Create sample customers
        customers = [
            Customer(name="John Smith", email="john.smith@email.com", phone="555-0101"),
            Customer(name="Jane Doe", email="jane.doe@email.com", phone="555-0102"),
            Customer(name="Mike Johnson", email="mike.johnson@email.com", phone="555-0103"),
            Customer(name="Sarah Wilson", email="sarah.wilson@email.com", phone="555-0104"),
            Customer(name="David Brown", email="david.brown@email.com", phone="555-0105")
        ]
        
        for customer in customers:
            db.session.add(customer)
        
        db.session.commit()
        
        # Create sample sales
        sales = [
            Sale(car_model="Toyota Camry", price=25000.00, sale_date=date(2024, 1, 15), customer_id=1),
            Sale(car_model="Honda Civic", price=22000.00, sale_date=date(2024, 2, 20), customer_id=2),
            Sale(car_model="Ford F-150", price=35000.00, sale_date=date(2024, 3, 10), customer_id=3),
            Sale(car_model="BMW 3 Series", price=40000.00, sale_date=date(2024, 3, 25), customer_id=1),
            Sale(car_model="Mercedes C-Class", price=45000.00, sale_date=date(2024, 4, 5), customer_id=4)
        ]
        
        for sale in sales:
            db.session.add(sale)
        
        db.session.commit()
        
        print("Sample data created successfully!")
        print(f"Created {len(customers)} customers and {len(sales)} sales.")

if __name__ == '__main__':
    create_sample_data()
