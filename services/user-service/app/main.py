from fastapi import FastAPI

app = FastAPI(title="CloudCart User Service")

@app.get("/")
def root():
    return {"service": "user-service", "status": "running"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/users")
def get_users():
    return {"users": [{"id": 1, "name": "Hari", "email": "hari@example.com"}, {"id": 2, "name": "John", "email": "john@example.com"}]}
