from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="CloudCart Product Service",
    version="1.0.0",
    description="Product management service for CloudCart",
)

# Allow frontend to access the Product Service
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:3001",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {
        "service": "product-service",
        "status": "running",
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
    }


products = [
    {
        "id": 1,
        "name": "Laptop",
        "description": "Business laptop",
        "price": 75000,
        "stock": 10,
    },
    {
        "id": 2,
        "name": "Smartphone",
        "description": "5G smartphone",
        "price": 45000,
        "stock": 25,
    },
    {
        "id": 3,
        "name": "Headphones",
        "description": "Wireless headphones",
        "price": 5000,
        "stock": 50,
    },
]


@app.get("/products")
def get_products():
    return {
        "products": products,
        "count": len(products),
    }


@app.get("/products/{product_id}")
def get_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product

    raise HTTPException(
        status_code=404,
        detail="Product not found",
    )