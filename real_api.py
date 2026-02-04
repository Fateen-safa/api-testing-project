"""
Real API with PostgreSQL Database Connection
This API connects to a real PostgreSQL database and performs actual CRUD operations.
"""

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import models
from database import SessionLocal, engine
from schemas import (
    User, UserCreate, UserUpdate, 
    Product, ProductCreate, ProductUpdate,
    Order, OrderCreate, OrderUpdate,
    OrderItem, OrderItemCreate
)
from crud import (
    get_user, get_users, create_user, update_user, delete_user,
    get_product, get_products, create_product, update_product, delete_product,
    get_order, get_orders, create_order, update_order, delete_order,
    get_user_by_username, get_user_by_email
)

# Create database tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Real API with PostgreSQL",
    description="A real API that connects to PostgreSQL database for actual data operations",
    version="1.0.0"
)

# Dependency to get database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def read_root():
    return {
        "message": "Welcome to the Real API with PostgreSQL!", 
        "version": "1.0.0",
        "docs": "/docs",
        "interactive_docs": "/docs",
        "redoc_docs": "/redoc"
    }

@app.get("/health")
def health_check():
    return {"status": "healthy", "database": "connected"}

# User endpoints
@app.get("/users", response_model=List[User])
def read_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    users = get_users(db, skip=skip, limit=limit)
    return users

@app.get("/users/{user_id}", response_model=User)
def read_user(user_id: int, db: Session = Depends(get_db)):
    user = get_user(db, user_id=user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@app.post("/users", response_model=User,
         summary="Create a new user",
         description="Create a new user account with username, email, and password")
def create_user_endpoint(user: UserCreate, db: Session = Depends(get_db)):
    # Check if user with username or email already exists
    existing_user_by_username = get_user_by_username(db, user.username)
    if existing_user_by_username:
        raise HTTPException(status_code=400, detail="Username already registered")
    
    existing_user_by_email = get_user_by_email(db, user.email)
    if existing_user_by_email:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    return create_user(db=db, user=user)

@app.put("/users/{user_id}", response_model=User,
       summary="Update user information",
       description="Update an existing user's information")
def update_user_endpoint(user_id: int, user_update: UserUpdate, db: Session = Depends(get_db)):
    user = get_user(db, user_id=user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Check if new username or email conflicts with other users
    if user_update.username:
        existing_user = get_user_by_username(db, user_update.username)
        if existing_user and existing_user.id != user_id:
            raise HTTPException(status_code=400, detail="Username already registered")
    
    if user_update.email:
        existing_user = get_user_by_email(db, user_update.email)
        if existing_user and existing_user.id != user_id:
            raise HTTPException(status_code=400, detail="Email already registered")
    
    return update_user(db=db, user_id=user_id, user_update=user_update)

@app.delete("/users/{user_id}")
def delete_user_endpoint(user_id: int, db: Session = Depends(get_db)):
    user = get_user(db, user_id=user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    success = delete_user(db=db, user_id=user_id)
    if not success:
        raise HTTPException(status_code=400, detail="Failed to delete user")
    return {"message": f"User {user_id} deleted successfully"}

# Product endpoints
@app.get("/products", response_model=List[Product])
def read_products(
    skip: int = 0, 
    limit: int = 100, 
    category: str = None, 
    in_stock: bool = None, 
    db: Session = Depends(get_db)
):
    products = get_products(db, skip=skip, limit=limit, category=category, in_stock=in_stock)
    return products

@app.get("/products/{product_id}", response_model=Product)
def read_product(product_id: int, db: Session = Depends(get_db)):
    product = get_product(db, product_id=product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@app.post("/products", response_model=Product,
         summary="Create a new product",
         description="Create a new product with name, price, category, and description")
def create_product_endpoint(product: ProductCreate, db: Session = Depends(get_db)):
    return create_product(db=db, product=product)

@app.put("/products/{product_id}", response_model=Product,
       summary="Update product information",
       description="Update an existing product's information")
def update_product_endpoint(product_id: int, product_update: ProductUpdate, db: Session = Depends(get_db)):
    product = get_product(db, product_id=product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    updated_product = update_product(db=db, product_id=product_id, product_update=product_update)
    if not updated_product:
        raise HTTPException(status_code=400, detail="Failed to update product")
    return updated_product

@app.delete("/products/{product_id}")
def delete_product_endpoint(product_id: int, db: Session = Depends(get_db)):
    product = get_product(db, product_id=product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    success = delete_product(db=db, product_id=product_id)
    if not success:
        raise HTTPException(status_code=400, detail="Failed to delete product")
    return {"message": f"Product {product_id} deleted successfully"}

# Order endpoints
@app.get("/orders", response_model=List[Order])
def read_orders(
    skip: int = 0, 
    limit: int = 100, 
    status: str = None, 
    user_id: int = None, 
    db: Session = Depends(get_db)
):
    orders = get_orders(db, skip=skip, limit=limit, status=status, user_id=user_id)
    return orders

@app.get("/orders/{order_id}", response_model=Order)
def read_order(order_id: int, db: Session = Depends(get_db)):
    order = get_order(db, order_id=order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order

@app.post("/orders", response_model=Order,
         summary="Create a new order",
         description="Create a new order with user ID and order items")
def create_order_endpoint(order: OrderCreate, db: Session = Depends(get_db)):
    try:
        return create_order(db=db, order=order)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.put("/orders/{order_id}", response_model=Order,
       summary="Update order status",
       description="Update an existing order's status")
def update_order_endpoint(order_id: int, order_update: OrderUpdate, db: Session = Depends(get_db)):
    order = get_order(db, order_id=order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    
    updated_order = update_order(db=db, order_id=order_id, order_update=order_update)
    if not updated_order:
        raise HTTPException(status_code=400, detail="Failed to update order")
    return updated_order

@app.delete("/orders/{order_id}")
def delete_order_endpoint(order_id: int, db: Session = Depends(get_db)):
    order = get_order(db, order_id=order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    
    success = delete_order(db=db, order_id=order_id)
    if not success:
        raise HTTPException(status_code=400, detail="Failed to delete order")
    return {"message": f"Order {order_id} deleted successfully"}

