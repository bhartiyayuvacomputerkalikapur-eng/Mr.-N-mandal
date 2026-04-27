"""Utility to normalize inactive slide entries."""
from app import create_app
from models import OfferSlide, db


if __name__ == "__main__":
    app = create_app()
    with app.app_context():
        slides = OfferSlide.query.filter_by(is_active=None).all()
        for slide in slides:
            slide.is_active = True
        db.session.commit()
    print("Slides fixed.")
