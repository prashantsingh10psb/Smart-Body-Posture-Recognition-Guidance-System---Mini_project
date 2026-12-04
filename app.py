"""
Smart Body Posture Recognition & Guidance System
Flask Application - Railway Deployment
"""

import time
from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS

from src.api.routes_posture import posture_bp
from src.api.routes_analytics import analytics_bp

from config.settings import (
    STATIC_DIR,
    DEBUG,
    LATENCY_SLA_MS,
    HOST,
    PORT
)


SERVER_START_TIME = time.time()


def create_app():

    app = Flask(
        __name__,
        static_folder=str(STATIC_DIR),
        static_url_path="/static"
    )

    # Enable CORS
    CORS(
        app,
        resources={
            r"/api/*": {
                "origins": "*"
            }
        }
    )

    # Register API routes
    app.register_blueprint(posture_bp)
    app.register_blueprint(analytics_bp)

    # Home page
    @app.route("/")
    def index():
        return send_from_directory(
            str(STATIC_DIR),
            "index.html"
        )

    # Health check
    @app.route("/api/health", methods=["GET"])
    def health_check():

        uptime = round(
            time.time() - SERVER_START_TIME,
            2
        )

        return jsonify({

            "status": "HEALTHY",

            "service": "Smart Body Posture Recognition & Guidance System",

            "version": "1.0.0",

            "uptimeSeconds": uptime,

            "targetFPS": 20,

            "latencySlaMs": LATENCY_SLA_MS,

            "nfrCompliance": {

                "availability": ">= 99.0%",

                "p95Latency": "<= 300 ms",

                "accuracy": ">= 95%",

                "autoTriggerReliability": ">= 98%"

            }

        }), 200

    # 404 handler
    @app.errorhandler(404)
    def not_found(error):

        return jsonify({

            "error": "Resource not found",

            "status": 404

        }), 404

    # 500 handler
    @app.errorhandler(500)
    def internal_error(error):

        app.logger.exception("Internal server error")

        return jsonify({

            "error": "Internal server error",

            "status": 500

        }), 500

    return app


# IMPORTANT:
# Gunicorn requires this global Flask application.

app = create_app()

# Compatibility with existing application naming
application = app


# Local execution
if __name__ == "__main__":

    print("============================================")

    print("Smart Body Posture Recognition System")

    print("============================================")

    print(f"Running on {HOST}:{PORT}")

    app.run(
        host=HOST,
        port=PORT,
        debug=DEBUG
    )
