"""
Script to initialize sample data in the PostgreSQL database
"""

from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models
from schemas import UserCreate, ProductCreate, OrderCreate, OrderItemCreate
from crud import create_user, create_product, create_order
from utils import get_password_hash

def init_db():
    # Create tables
    models.Base.metadata.create_all(bind=engine)
    
    # Create a database session
    db = SessionLocal()
    
    try:
        # Create sample users
        print("Creating sample users...")
        
        # Check if users already exist
        if db.query(models.User).count() == 0:
            # Create sample users with hashed passwords
            user1_data = UserCreate(
                username="john_doe",
                email="john@example.com",
                first_name="John",
                last_name="Doe",
                is_active=True,
                password="pass123"
            )
            user1 = create_user(db, user1_data)
            print(f"Created user: {user1.username}")

            user2_data = UserCreate(
                username="jane_smith",
                email="jane@example.com",
                first_name="Jane",
                last_name="Smith",
                is_active=True,
                password="pass123"
            )
            user2 = create_user(db, user2_data)
            print(f"Created user: {user2.username}")

            user3_data = UserCreate(
                username="bob_johnson",
                email="bob@example.com",
                first_name="Bob",
                last_name="Johnson",
                is_active=False,
                password="pass123"
            )
            user3 = create_user(db, user3_data)
            print(f"Created user: {user3.username}")
        else:
            print("Users already exist, skipping user creation")
        
        # Create sample products
        print("Creating sample products...")
        
        if db.query(models.Product).count() == 0:
            # Create sample products
            product1_data = ProductCreate(
                name="Laptop",
                price=999.99,
                category="Electronics",
                in_stock=True,
                description="High-performance laptop for work and gaming"
            )
            product1 = create_product(db, product1_data)
            print(f"Created product: {product1.name}")

            product2_data = ProductCreate(
                name="Wireless Mouse",
                price=29.99,
                category="Electronics",
                in_stock=True,
                description="Ergonomic wireless mouse"
            )
            product2 = create_product(db, product2_data)
            print(f"Created product: {product2.name}")

            product3_data = ProductCreate(
                name="Mechanical Keyboard",
                price=89.99,
                category="Electronics",
                in_stock=False,
                description="RGB mechanical keyboard with blue switches"
            )
            product3 = create_product(db, product3_data)
            print(f"Created product: {product3.name}")

            product4_data = ProductCreate(
                name="Office Chair",
                price=199.99,
                category="Furniture",
                in_stock=True,
                description="Ergonomic office chair with lumbar support"
            )
            product4 = create_product(db, product4_data)
            print(f"Created product: {product4.name}")

            product5_data = ProductCreate(
                name="External Hard Drive",
                price=129.99,
                category="Electronics",
                in_stock=True,
                description="1TB external hard drive USB 3.0"
            )
            product5 = create_product(db, product5_data)
            print(f"Created product: {product5.name}")
        else:
            print("Products already exist, skipping product creation")
        
        # Create sample orders
        print("Creating sample orders...")
        
        if db.query(models.Order).count() == 0:
            # Create sample orders
            # First user orders laptop and mouse
            order1_data = OrderCreate(
                user_id=1,
                total_amount=1029.98,
                status="completed",
                items=[
                    OrderItemCreate(product_id=1, quantity=1, price_at_time=999.99),
                    OrderItemCreate(product_id=2, quantity=1, price_at_time=29.99)
                ]
            )
            order1 = create_order(db, order1_data)
            print(f"Created order: {order1.id} for user {order1.user_id}")

            # Second user orders external hard drive
            order2_data = OrderCreate(
                user_id=2,
                total_amount=129.99,
                status="pending",
                items=[
                    OrderItemCreate(product_id=5, quantity=1, price_at_time=129.99)
                ]
            )
            order2 = create_order(db, order2_data)
            print(f"Created order: {order2.id} for user {order2.user_id}")

            # First user orders office chair
            order3_data = OrderCreate(
                user_id=1,
                total_amount=199.99,
                status="shipped",
                items=[
                    OrderItemCreate(product_id=4, quantity=1, price_at_time=199.99)
                ]
            )
            order3 = create_order(db, order3_data)
            print(f"Created order: {order3.id} for user {order3.user_id}")
        else:
            print("Orders already exist, skipping order creation")
            
        print("Sample data initialization completed!")
        
    except Exception as e:
        print(f"Error initializing sample data: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    init_db()