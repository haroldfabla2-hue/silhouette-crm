import os
from fastapi import FastAPI
from app.database import engine, Base
from app.routers import businesses, leads, clients, payments

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Silhouette CRM",
    description="CRM Backend for Silhouette Agency - Manages leads, clients, businesses & payments",
    version="0.1.0",
)

app.include_router(businesses.router)
app.include_router(leads.router)
app.include_router(clients.router)
app.include_router(payments.router)


@app.get("/")
def root():
    return {"status": "ok", "service": "silhouette-crm", "version": "0.1.0"}


@app.get("/health")
def health():
    return {"status": "healthy"}
