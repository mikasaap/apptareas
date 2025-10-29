from flask import Flask, redirect, url_for, session
app = Flask(__name__, template_folder='views')
app.secret_key = 'your_secret_key_here'
from controllers.auth_controllers import auth_bp
app.register_blueprint(auth_bp)
from controllers.dashboard_controllers import dashboard_bp
app.register_blueprint(dashboard_bp)
@app.route('/')
def home():
    return redirect(url_for('auth.login'))

if __name__ == '__main__':
    app.run(debug=True)