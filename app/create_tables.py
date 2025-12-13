
from app.db import engine, Base

from app.models import user, order, restaurant, delivery  # noqa: F401

def main():
    Base.metadata.create_all(bind=engine)
    print("✅ Tables created successfully")

if __name__ == "__main__":
    main()
