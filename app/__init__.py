from flask import Flask, jsonify


def create_app():
    app = Flask(__name__)

    @app.get("/health")
    def health():
        return jsonify(status="ok")

    @app.errorhandler(404)
    def not_found(_):
        return jsonify(error="not found"), 404

    from .routes import bp
    app.register_blueprint(bp, url_prefix="/api")
    return app
