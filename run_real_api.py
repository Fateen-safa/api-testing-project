"""
Script to run the real API server that connects to PostgreSQL
"""

import uvicorn
import sys
import os

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

if __name__ == "__main__":
    print("Starting Real API Server with PostgreSQL Connection...")
    print("Visit http://127.0.0.1:8002/docs for API documentation")
    print("API endpoints available for testing:")
    print("  - GET /users - Get all users from database")
    print("  - GET /products - Get all products from database")
    print("  - GET /orders - Get all orders from database")
    print("  - POST /users - Create a new user in database")
    print("  - Various other CRUD operations")
    print("-" * 50)
    
    uvicorn.run(
        "real_api:app",
        host="127.0.0.1",
        port=8002,
        reload=True,
        log_level="info"
    )