from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import httpx

app = FastAPI(
    title="CloudCart Order Service",
    version="1.0.0",
    description="Order management service for CloudCart",
)

# Product Service URL
PRODUCT_SERVICE_URL = "http://localhost:8002"


# Request models
class OrderItem(BaseModel):
    product_id: int
    quantity: int


class OrderCreate(BaseModel):
    user_id: int
    items: list[OrderItem]


# In-memory orders
orders = []


@app.get("/")
def root():
    return {
        "service": "order-service",
        "status": "running",
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
    }


@app.post("/orders")
async def create_order(order: OrderCreate):

    # Validate every product before creating the order
    async with httpx.AsyncClient() as client:

        for item in order.items:

            try:
                response = await client.get(
                    f"{PRODUCT_SERVICE_URL}/products/{item.product_id}"
                )
            except httpx.RequestError:
                raise HTTPException(
                    status_code=503,
                    detail="Product Service is unavailable",
                )

            # Product does not exist
            if response.status_code == 404:
                raise HTTPException(
                    status_code=404,
                    detail=f"Product {item.product_id} not found",
                )

            # Unexpected response
            if response.status_code != 200:
                raise HTTPException(
                    status_code=502,
                    detail="Failed to validate product",
                )

            product = response.json()

            # Validate quantity
            if item.quantity <= 0:
                raise HTTPException(
                    status_code=400,
                    detail="Quantity must be greater than 0",
                )

            # Check stock
            if item.quantity > product["stock"]:
                raise HTTPException(
                    status_code=400,
                    detail=(
                        f"Insufficient stock for product "
                        f"{item.product_id}. "
                        f"Available stock: {product['stock']}"
                    ),
                )

    # Create order after all products pass validation
    new_order = {
        "id": len(orders) + 1,
        "user_id": order.user_id,
        "items": [item.model_dump() for item in order.items],
        "status": "created",
    }

    orders.append(new_order)

    return new_order


@app.get("/orders")
def get_orders():
    return {
        "orders": orders,
        "count": len(orders),
    }


@app.get("/orders/{order_id}")
def get_order(order_id: int):

    for order in orders:
        if order["id"] == order_id:
            return order

    raise HTTPException(
        status_code=404,
        detail="Order not found",
    )

