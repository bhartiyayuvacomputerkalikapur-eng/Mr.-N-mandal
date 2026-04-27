"""Utility script to insert default offer slides."""
from app import create_app
from models import OfferSlide, db

DEFAULT_SLIDES = [
    ("Summer Sale", "uploads/summer-sale.jpg"),
    ("Weekend Offer", "uploads/weekend-offer.jpg"),
]


if __name__ == "__main__":
    app = create_app()
    with app.app_context():
        for title, image_path in DEFAULT_SLIDES:
            db.session.add(OfferSlide(title=title, image_path=image_path))
        db.session.commit()
    print("Slides added successfully.")
