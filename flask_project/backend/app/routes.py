from flask import render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_user, logout_user, current_user, login_required
from .models import Person, User
from .forms import RegistrationForm, LoginForm, PersonForm


def register_routes(app, db):

    def validate_password(password):
        if len(password) < 8:
            flash('Password must be at least 8 characters', 'error')
            return False
        return True


    @app.route('/', methods=['GET', 'POST'])
    def index():
        form = PersonForm()
        if form.validate_on_submit():  # Replaces request.method check
            try:
                person = Person(
                    name=form.name.data,
                    age=form.age.data,
                    job=form.job.data
                )
                db.session.add(person)
                db.session.commit()
                flash('Person added successfully!', 'success')
                return redirect(url_for('index'))
            except ValueError:
                flash('Invalid age value', 'error')
        
        people = Person.query.all()
        return render_template('index.html', form=form, people=people)



    @app.route('/delete/<pid>', methods=['POST'])
    @login_required
    def delete(pid):
        person = Person.query.get(pid)
        if not person:
            flash('Person not found', 'error')
        else:
            db.session.delete(person)
            db.session.commit()
            flash('Person Deleted', 'success')
        return redirect(url_for('index'))



    @app.route('/signup', methods=['GET', 'POST'])
    def signup():
        if current_user.is_authenticated:
            return redirect(url_for('index'))

        form = RegistrationForm()
    
        if form.validate_on_submit():
            try:
                user = User(
                    username=form.username.data,
                    email=form.email.data
                )
                user.set_password(form.password.data)
                db.session.add(user)
                db.session.commit()
                flash('Account created! Please login', 'success')
                return redirect(url_for('login'))
            except Exception as e:
                db.session.rollback()
                flash('Error creating account', 'error')
    
    # This will show form errors in the template
        for field, errors in form.errors.items():
            for error in errors:
                flash(f"{field}: {error}", 'error')
    
        return render_template('signup.html', form=form)



    @app.route('/login', methods=['GET', 'POST'])
    def login():
        if current_user.is_authenticated:
            return redirect(url_for('index'))

        form = LoginForm()

        if form.validate_on_submit():
            user = User.query.filter_by(username=form.username.data).first()
            if user and user.check_password(form.password.data):
                login_user(user, remember=True)
                next_page = request.args.get('next') or url_for('index')
                return redirect(next_page)
            flash('Invalid username or password', 'error')

        return render_template('login.html', form=form)



    @app.route('/logout')
    @login_required
    def logout():
        logout_user()
        flash('You have been logged out', 'info')
        return redirect(url_for('login'))

    @app.route('/testdb')
    def testdb():
        try:
            users = User.query.all()
            return f"Database connection working. Users: {len(users)}"
        except Exception as e:
            return f"Database error: {str(e)}", 500

