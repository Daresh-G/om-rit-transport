from flask import Flask, render_template, session, redirect
from flask_cors import CORS
from flask_talisman import Talisman
from app.models import db
from app.auth import auth_bp
from app.admin_api import admin_bp
from app.tracking_api import tracking_bp
from app.bus_api import bus_bp
import app.sos_logic # Triggers registration on tracking_bp
from flask_apscheduler import APScheduler
import datetime
import os
from dotenv import load_dotenv

load_dotenv()

def create_app():
    app = Flask(__name__)
    Talisman(app, content_security_policy=None) # CSP disabled for demo simplicity with Leaflet

    # Security Configurations
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'fallback-very-secret-key')
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:///transport.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # Scheduler Config
    app.config['SCHEDULER_API_ENABLED'] = True
    scheduler = APScheduler()

    db.init_app(app)
    CORS(app)

    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(admin_bp, url_prefix='/api/admin')
    app.register_blueprint(tracking_bp, url_prefix='/api/tracking')
    app.register_blueprint(bus_bp, url_prefix='/api/bus')

    @app.route('/login')
    def login_page():
        return render_template('login.html')

    @app.route('/admin')
    def admin_portal():
        if session.get('role') != 'admin': return redirect('/login')
        return render_template('admin.html', role='admin')

    @app.route('/')
    @app.route('/student')
    def student_portal():
        if not session.get('role'): return redirect('/login')
        return render_template('student.html', role=session.get('role'))

    @app.route('/driver')
    def driver_portal():
        if session.get('role') != 'driver': return redirect('/login')
        return render_template('driver.html', role='driver')

    with app.app_context():
        db.create_all()

        # Initialize Scheduler
        from app.tasks import midnight_reset
        scheduler.init_app(app)
        scheduler.start()

        # Schedule the midnight reset task
        @scheduler.task('cron', id='midnight_reset_job', hour=0, minute=0)
        def scheduled_midnight_reset():
            with app.app_context():
                success, count = midnight_reset()
                print(f"[{datetime.datetime.now()}] Midnight Reset Executed: {success}, {count} records archived.")

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, port=5000)
