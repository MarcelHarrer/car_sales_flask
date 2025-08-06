from flask import render_template, redirect, url_for, flash, request
from app import db
from app.customers import bp
from app.models import Customer
from app.forms import CustomerForm

@bp.route('/')
def list_customers():
    customers = Customer.query.all()
    return render_template('customers/list.html', customers=customers)

@bp.route('/add', methods=['GET', 'POST'])
def add_customer():
    form = CustomerForm()
    if form.validate_on_submit():
        customer = Customer(
            name=form.name.data,
            email=form.email.data,
            phone=form.phone.data
        )
        db.session.add(customer)
        db.session.commit()
        flash('Customer added successfully!', 'success')
        return redirect(url_for('customers.list_customers'))
    return render_template('customers/add.html', form=form)
