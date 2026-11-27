from flask_wtf import FlaskForm

from wtforms import StringField, SelectField, SubmitField, PasswordField 

from wtforms.validators import DataRequired, Length



class RobotForm(FlaskForm):
    robot_model = StringField("Robot Model", validators=[DataRequired()])
    vendor  = StringField("Vendor", validators=[DataRequired()])
    serial_number  = StringField("Serial Number", validators=[DataRequired(), Length(max=11)])

    purpose = SelectField("Purpose", choices=[("LastMile", "LastMile"), ("Sorting", "Sorting"), ("Transport", "Transport"), ("Cleaning", "Cleaning")], validators=[DataRequired()])
    operational_status = SelectField("operational_status", choices=[("Active", "Active"), ("Charging", "Charging"), ("Maintenance", "Maintenance")], validators=[DataRequired()])
    location_id = SelectField("operational_status", coerce=int, validators=[DataRequired()])

    submit = SubmitField("Register Robot")

class LoginForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired()])
    password  = PasswordField("Password", validators=[DataRequired()])
    submit = SubmitField("Log in")