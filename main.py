# Import FastAPI and dependency tools
from fastapi import Depends, FastAPI

# Import Pydantic model (used for request validation)
from models import Product, Book

# Import database session and engine
from database import SessionLocal, engine

# Import SQLAlchemy table models
import databaseModels

# Import SQLAlchemy Session type
from sqlalchemy.orm import Session


# Create FastAPI application
app = FastAPI()

# This will create tables in PostgreSQL if they don't exist
databaseModels.Base.metadata.create_all(bind=engine)


# Function to insert default data when the app starts
def init_db():

    # Create database session
    db = SessionLocal()

    # Count how many records exist in the Product table
    count = db.query(databaseModels.Product).count()

    # If table is empty then insert default products
    if count == 0:
        for product in products:

            # Convert Pydantic model → SQLAlchemy model
            db.add(databaseModels.Product(**product.model_dump()))

    # Save changes to database
    db.commit()


# Run initialization function
init_db()


# Dependency function used to get database session
def getDB():

    # Create database connection
    db = SessionLocal()

    try:
        # Give DB session to API endpoint
        yield db

    finally:
        # Close DB connection after request finishes
        db.close()


# Root endpoint
@app.get("/")
def greet():
    return "Hello Sahil"


# Get all products from database
@app.get("/products")
def getAllProducts(db: Session = Depends(getDB)):

    # Query all rows from products table
    db_products = db.query(databaseModels.Product).all()

    return db_products


# Get product by ID
@app.get("/product/{id}")
def getProductsbyId(id: int, db: Session = Depends(getDB)):

    # Filter product using ID
    db_product = db.query(databaseModels.Product).filter(
        databaseModels.Product.id == id
    ).first()

    if db_product:
        return db_product

    return "product not found"


# Create new product
@app.post("/product")
def add_product(product: Product, db: Session = Depends(getDB)):

    # Convert request body into SQLAlchemy object
    new_product = databaseModels.Product(**product.model_dump())

    # Add to database session
    db.add(new_product)

    # Save changes
    db.commit()

    # Refresh to get generated values like ID
    db.refresh(new_product)

    return {
        "message": "Product added successfully",
        "data": new_product
    }


# Update existing product
@app.put("/product/{id}")
def updateProduct(id: int, product: Product, db: Session = Depends(getDB)):

    # Find product in database
    db_product = db.query(databaseModels.Product).filter(
        databaseModels.Product.id == id
    ).first()

    if not db_product:
        return {"message": "No product found"}

    # Update fields dynamically
    for key, value in product.model_dump().items():
        setattr(db_product, key, value)

    # Save changes
    db.commit()

    # Refresh object
    db.refresh(db_product)

    return {
        "message": "Product updated successfully",
        "data": db_product
    }


# Delete product
@app.delete("/product/{id}")
def delete_product(id: int, db: Session = Depends(getDB)):

    # Find product in DB
    db_product = db.query(databaseModels.Product).filter(
        databaseModels.Product.id == id
    ).first()

    if not db_product:
        return {"message": "Product not found"}

    # Delete record
    db.delete(db_product)

    # Commit changes
    db.commit()

    return {"message": "Product deleted"}






@app.post("/book")
def add_book(book: Book, db: Session = Depends(getDB)):
    new_Book = databaseModels.Book(**book.model_dump())
    db.add(new_Book)
    db.commit()
    db.refresh(new_Book)
    return {"message": "Book added", "data": new_Book}

@app.get("/books")
def get_books(db: Session = Depends(getDB)):
    all_books = db.query(databaseModels.Book).all()
    return {"message": "All Books: ", "Data": all_books}

@app.get("/book/{id}")
def get_books_by_id(id:int, db:Session = Depends(getDB)):
    get_book = db.query(databaseModels.Book).filter(databaseModels.Book.id == id).first()
    if not get_book:
        return {"message" : "Book not found"}
    return {"message":"Book found", "Data": get_book}

@app.put("/book/{id}")
def update_Book_by_id(id: int, book: Book, db: Session = Depends(getDB)):
    getBook = db.query(databaseModels.Book).filter(databaseModels.Book.id == id).first()
    if not getBook:
        return {"message": "Book not found"}
    for key, value in book.model_dump().items():
        setattr(getBook, key, value)
    db.commit()
    db.refresh(getBook)
    return {
        "message": "Book updated successfully",
        "data": getBook
    }

@app.delete("/book")
def delete_book(id: int, db: Session = Depends(getDB)):
    db_book = db.query(databaseModels.Book).filter(databaseModels.Book.id == id).first()

    if not db_book:  return {"message": "Book not found"}
    db.delete(db_book)
    db.commit()
    return {"message": "Book deleted"}
