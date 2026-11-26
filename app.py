from flask import (
    Flask,
    render_template,
    request,
    redirect
)

from flask_login import (
    LoginManager,
    login_user,
    login_required,
    logout_user,
    current_user
)

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

from models import db, User

app = Flask(__name__)

app.config['SECRET_KEY'] = 'cvforge_secret'

app.config['SQLALCHEMY_DATABASE_URI'] = \
'sqlite:///cvforge.db'

db.init_app(app)


login_manager = LoginManager()

login_manager.init_app(app)

login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):

    return User.query.get(int(user_id))


@app.route('/')
def home():
    return render_template('home.html')


@app.route(
    '/login',
    methods=['GET','POST']
)
def login():

    if request.method == 'POST':

        email = request.form['email']

        password = request.form['password']

        user = User.query.filter_by(
            email=email
        ).first()

        if user and check_password_hash(
            user.password,
            password
        ):

            login_user(user)

            return redirect('/dashboard')

    return render_template('login.html')

@app.route(
    '/register',
    methods=['GET','POST']
)
def register():

    if request.method == 'POST':

        fullname = request.form['fullname']

        email = request.form['email']

        password = generate_password_hash(
            request.form['password']
        )

        user = User(
            fullname=fullname,
            email=email,
            password=password
        )

        db.session.add(user)

        db.session.commit()

        return redirect('/login')

    return render_template(
        'register.html'
    )

@app.route('/dashboard')

@login_required
def dashboard():

    return render_template(
        'dashboard.html'
    )

@app.route('/logout')

@login_required
def logout():

    logout_user()

    return redirect('/')


@app.route('/builder')
def builder():
    return render_template('builder.html')

with app.app_context():
    db.create_all()



if __name__ == '__main__':
    app.run(debug=True)