"""Main Flask application for Joygini Manson."""
from __future__ import annotations

from flask import Flask, render_template

from config import DevelopmentConfig
from models import db


def create_app(config_object=DevelopmentConfig) -> Flask:
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(config_object)

    db.init_app(app)

    with app.app_context():
        db.create_all()

    @app.route("/")
    def index():
        return render_template("index.html")

    @app.route("/shop")
    def shop():
        return render_template("shop.html")

    @app.route("/cart")
    def cart():
        return render_template("cart.html")

    @app.route("/checkout")
    def checkout():
        return render_template("checkout.html")

    @app.route("/order-confirmation")
    def order_confirmation():
        return render_template("order_confirmation.html")

    @app.route("/product/<int:product_id>")
    def product_detail(product_id: int):
        return render_template("product_detail.html", product_id=product_id)

    @app.route("/admin/dashboard")
    def admin_dashboard():
        return render_template("admin/dashboard.html")

    @app.route("/employee/dashboard")
    def employee_dashboard():
        return render_template("employee/dashboard.html")

    return app


app = create_app()
