from flask import Flask, render_template, redirect, url_for
from config import Config
from db import init_db

from routes.auth_routes import auth_bp
from routes.donor_routes import donor_bp
from routes.emergency_routes import emergency_bp
from routes.admin_routes import admin_bp
from routes.community_routes import community_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Init DB
    try:
        init_db()
    except Exception as e:
        print(f"⚠️  DB init warning: {e}")

    # Register blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(donor_bp)
    app.register_blueprint(emergency_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(community_bp)

    @app.route("/")
    def index():
        return render_template("index.html")

    @app.route("/api/stats")
    def api_stats():
        from controllers.donor_controller import get_stats
        from flask import jsonify
        return jsonify(get_stats())

    @app.errorhandler(404)
    def not_found(e):
        return render_template("404.html"), 404

    @app.errorhandler(500)
    def server_error(e):
        return render_template("500.html"), 500

    @app.after_request
    def add_header(response):
        # Prevent caching for authenticated routes
        if 'Cache-Control' not in response.headers:
            response.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate, post-check=0, pre-check=0, max-age=0'
            response.headers['Pragma'] = 'no-cache'
            response.headers['Expires'] = '-1'
        return response

    return app

if __name__ == "__main__":
    app = create_app()
    print("=" * 45)
    print("🩸 RAKSHAK Flask Server Starting")
    print("👉  http://127.0.0.1:5000")
    print("=" * 45)
    app.run(debug=True, host="0.0.0.0", port=5000)
