# Silhouette CRM

Backend CRM para Silhouette Agency. Gestiona negocios, leads, clientes y pagos.

## Stack
- **FastAPI** + **SQLAlchemy** + **PostgreSQL**
- Docker & Docker Compose

## Quick Start

```bash
cp .env.example .env
docker-compose up --build
```

API disponible en `http://localhost:8000`  
Docs en `http://localhost:8000/docs`

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| POST | /businesses | Crear negocio |
| GET | /businesses | Listar negocios |
| POST | /leads | Crear lead |
| GET | /leads | Listar leads |
| PUT | /leads/{id}/status | Actualizar status |
| GET | /clients | Listar clientes |
| POST | /clients | Crear cliente |
| POST | /payments/webhook | Webhook de pagos |

## Environment Variables

| Variable | Description |
|----------|-------------|
| DATABASE_URL | PostgreSQL connection string |
| JWT_SECRET | Secret for JWT tokens |
| MERCADO_PAGO_KEY | Mercado Pago API key |
| PAYPAL_CLIENT_ID | PayPal client ID |
