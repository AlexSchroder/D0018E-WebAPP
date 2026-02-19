from . import db
from .models import Product

def seed_products():
    
    if Product.query.first():
        return

    demo = [
        Product(name="Whey Protein 1kg", category="Protein", price=299.00, stock=20, image_file="WheyProtein.jpg",
                description="Basic whey protein for recovery."),
        Product(name="Creatine Monohydrate 300g", category="Creatine", price=179.00, stock=15, image_file="creatin.jpg",
                description="Strength and performance support."),
        Product(name="Pre-Workout", category="Energy", price=219.00, stock=10, image_file="PreWork.jpg",
                description="Energy and focus before training."),
        Product(name="Omega-3 Capsules", category="Health", price=129.00, stock=25, image_file="OM3.jpg",
                description="Daily omega-3 supplement."),
        Product(name="Multivitamin", category="Vitamins", price=99.00, stock=30, image_file="Mult.jpg",
                description="General vitamin support."),
    ]
    db.session.add_all(demo)
    db.session.commit()
