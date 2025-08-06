from flask import render_template, redirect, url_for, flash
from app import db
from app.sales import bp
from app.models import Sale
from app.forms import SaleForm

@bp.route('/')
def list_sales():
    sales = Sale.query.all()
    return render_template('sales/list.html', sales=sales)

@bp.route('/add', methods=['GET', 'POST'])
def add_sale():
    form = SaleForm()
    if form.validate_on_submit():
        sale = Sale(
            car_model=form.car_model.data,
            price=form.price.data,
            sale_date=form.sale_date.data,
            customer_id=form.customer_id.data
        )
        db.session.add(sale)
        db.session.commit()
        flash('Sale added successfully!', 'success')
        return redirect(url_for('sales.list_sales'))
    return render_template('sales/add.html', form=form)
