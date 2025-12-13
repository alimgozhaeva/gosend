from app.models.user import User
from app.models.restaurant import Restaurant
from app.models.order import Order


def seed_data(db):
    # ---- Users ----
    if db.query(User).count() == 0:
        user = User(
            email="user@test.com",
            full_name="Test User",
            hashed_password="test",
        )
        db.add(user)
        db.commit()

    # ---- Restaurants ----
    if db.query(Restaurant).count() == 0:
        restaurant = Restaurant(
            name="Test Restaurant",
            address="Almaty center",
        )
        db.add(restaurant)
        db.commit()

    # ---- Orders ----
    if db.query(Order).count() == 0:
        order = Order(
            user_id=1,
            restaurant_id=1,
            address="Almaty, Abay 10",   
            total_price=2500.0,         
            status="created",
        )
        db.add(order)
        db.commit()
