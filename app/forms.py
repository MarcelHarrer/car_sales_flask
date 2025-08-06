from flask_wtf import FlaskForm
from wtforms import StringField, SelectField, DecimalField, DateField
from wtforms.validators import DataRequired, Email, NumberRange
from app.models import Customer

class CustomerForm(FlaskForm):
    name = StringField('Name', validators=[DataRequired()])
    email = StringField('Email', validators=[DataRequired(), Email()])
    phone = StringField('Phone', validators=[DataRequired()])

class SaleForm(FlaskForm):
    car_model = StringField('Car Model', validators=[DataRequired()])
    price = DecimalField('Price', validators=[DataRequired(), NumberRange(min=0)])
    sale_date = DateField('Sale Date', validators=[DataRequired()])
    customer_id = SelectField('Customer', choices=[], coerce=int, validators=[DataRequired()])
    
    def __init__(self, *args, **kwargs):
        super(SaleForm, self).__init__(*args, **kwargs)
        self.customer_id.choices = [(c.id, c.name) for c in Customer.query.all()]
