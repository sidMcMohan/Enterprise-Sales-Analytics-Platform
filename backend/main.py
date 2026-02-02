from fastapi import FastAPI
from backend.routers import analytics
import uvicorn

app = FastAPI(
    title="Enterprise Sales Analytics API",
    description="API for querying aggregated sales data from the data warehouse.",
    version="1.0.0"
)

# Include Routers
app.include_router(analytics.router)

@app.get("/")
def root():
    return {"message": "Welcome to the Sales Analytics API. Visit /docs for Swagger UI."}

if __name__ == "__main__":
    uvicorn.run("backend.main:app", host="0.0.0.0", port=8000, reload=True)
