"""Clean slides data utility."""
from app import create_app
from models import OfferSlide, db


if __name__ == "__main__":
    app = create_app()
    with app.app_context():
        duplicates = {}
        for slide in OfferSlide.query.all():
            key = (slide.title.lower().strip(), slide.image_path)
            if key in duplicates:
                db.session.delete(slide)
            else:
                duplicates[key] = slide.id
        db.session.commit()
    print("Duplicate slides removed.")
