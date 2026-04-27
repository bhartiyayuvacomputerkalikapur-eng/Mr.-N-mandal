"""Bulk update offer image paths."""
from app import create_app
from models import OfferSlide, db

OLD_PREFIX = "uploads/"
NEW_PREFIX = "static/uploads/"


if __name__ == "__main__":
    app = create_app()
    with app.app_context():
        slides = OfferSlide.query.all()
        for slide in slides:
            if slide.image_path.startswith(OLD_PREFIX):
                slide.image_path = slide.image_path.replace(OLD_PREFIX, NEW_PREFIX, 1)
        db.session.commit()
    print("Offer image paths updated.")
