# VoiceLedger AI

VoiceLedger AI is an AI-powered ERP Assistant that automates business operations by converting customer conversations into structured business records.

The system processes uploaded audio recordings (and is designed to support WhatsApp voice messages), transcribes them using Sarvam AI, extracts business intent using a Large Language Model (Groq), and automatically creates orders, updates inventory, records transactions, and stores all information in PostgreSQL.

---

## Features

### AI Automation

- Upload business call recordings
- Speech-to-Text using Sarvam AI
- AI-powered business intent extraction using Groq LLM
- Automatic order creation
- Automatic customer identification
- Automatic supplier identification
- Automatic inventory updates
- Business query assistant
- Owner analytics assistant

### Business Modules

- Customer Management
- Supplier Management
- Product Management
- Inventory Management
- Order Management
- Transaction Management
- Communication History
- Audit Logs

### Backend

- FastAPI REST APIs
- SQLAlchemy ORM
- PostgreSQL
- JWT Authentication
- Modular Service Layer
- Environment Configuration
- Logging

### Frontend

- Dashboard
- Upload Audio
- Customers
- Products
- Inventory
- Orders
- Transactions
- Communication History
- Audit Logs

---

# Technology Stack

## Backend

- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
- Alembic

## AI

- Sarvam AI
- Groq LLM
- OpenAI Compatible SDK

## Authentication

- JWT
- Passlib
- BCrypt

## Frontend

- HTML
- CSS
- JavaScript

---

# Project Architecture

```
Customer Audio
        │
        ▼
 Upload API
        │
        ▼
 Sarvam AI
 Speech-to-Text
        │
        ▼
 Transcript
        │
        ▼
 Groq LLM
 Intent Extraction
        │
        ▼
 Business Engine
        │
 ┌──────┼───────────────┐
 │      │               │
 ▼      ▼               ▼
Orders Inventory Customers
        │
        ▼
 PostgreSQL
        │
        ▼
 Dashboard APIs
        │
        ▼
 Frontend
```

---

# Project Structure

```
VoiceLedger-AI
│
├── backend
│   ├── config
│   ├── database
│   ├── dependencies
│   ├── exceptions
│   ├── middleware
│   ├── models
│   ├── prompts
│   ├── routes
│   ├── schemas
│   ├── services
│   ├── telephony
│   ├── uploads
│   ├── tests
│   ├── app.py
│   └── .env.example
│
├── database
│   ├── schema.sql
│   ├── constraints.sql
│   ├── indexes.sql
│   ├── triggers.sql
│   ├── views.sql
│   ├── seed.sql
│   └── er_diagram.md
│
├── frontend
│   ├── assets
│   ├── css
│   ├── js
│   ├── components
│   ├── index.html
│   ├── upload.html
│   ├── customers.html
│   ├── products.html
│   ├── inventory.html
│   ├── orders.html
│   ├── transactions.html
│   ├── communication.html
│   ├── audit.html
│   └── owner.html
│
├── docs
│
├── README.md
└── requirements.txt
```

---

# AI Workflow

```
Audio Recording
        │
        ▼
Sarvam AI
        │
        ▼
Transcript
        │
        ▼
Groq LLM
        │
        ▼
Business Intent
        │
        ▼
Business Engine
        │
        ▼
Customer
Supplier
Product
Order
Inventory
Transaction
        │
        ▼
PostgreSQL Database
```

---

# Main Backend Components

## Config

- Environment configuration
- Logging
- Application settings

## Models

Database entities

- Users
- Customers
- Suppliers
- Products
- Inventory
- Orders
- Order Items
- Transactions
- Calls
- Audit Logs
- Communication History

## Services

Business logic layer

- AI Service
- Sarvam Service
- Pipeline Service
- Business Engine
- Customer Service
- Supplier Service
- Product Service
- Inventory Service
- Order Service
- Transaction Service
- Dashboard Service
- Owner AI Service
- Query Engine

## Routes

REST APIs

- Dashboard
- Upload Audio
- Customers
- Products
- Suppliers
- Inventory
- Orders
- Transactions
- Communication
- Audit
- WhatsApp
- Telephony

---

# Database

The project includes complete database scripts.

- Database Schema
- Constraints
- Indexes
- Views
- Triggers
- Seed Data
- ER Diagram

---

# WhatsApp Integration

The project includes an implementation of the WhatsApp Business Cloud API webhook.

Implemented:

- Webhook endpoint
- Webhook verification
- Receiving customer text messages
- Receiving customer voice notes
- Message parsing

Planned production workflow:

```
Customer Message

↓

WhatsApp Webhook

↓

Voice Note Download

↓

Sarvam AI

↓

Groq LLM

↓

Business Engine

↓

Automatic Order Creation

↓

PostgreSQL

↓

Customer Confirmation
```

> **Note:** The webhook was successfully implemented and tested using Meta's developer environment. Production deployment is currently pending WhatsApp Business verification and business certification requirements.

---

# Installation

## Clone Repository

```bash
git clone https://github.com/yourusername/VoiceLedger-AI.git

cd VoiceLedger-AI
```

---

## Create Virtual Environment

Windows

```bash
python -m venv venv

venv\Scripts\activate
```

Linux / macOS

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment

Create a `.env` file inside the `backend` folder using `.env.example`.

Example:

```env
APP_NAME=VoiceLedger AI
APP_VERSION=1.0.0
APP_ENV=development
DEBUG=True

HOST=127.0.0.1
PORT=8000

DATABASE_URL=postgresql://postgres:password@localhost:5432/voice_ledger

LLM_PROVIDER=groq
GROQ_API_KEY=your_groq_api_key
LLM_MODEL=openai/gpt-oss-20b

SARVAM_API_KEY=your_sarvam_api_key

WHATSAPP_API_VERSION=v25.0
WHATSAPP_ACCESS_TOKEN=
WHATSAPP_PHONE_NUMBER_ID=
WHATSAPP_VERIFY_TOKEN=

SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60

SYSTEM_USER_ID=your_system_user_id
```

---
If you face environment config issues try keeping .env in config folder
---

# Database Setup

Create a PostgreSQL database.

```sql
CREATE DATABASE voice_ledger;
```

Run your schema and seed scripts or Alembic migrations if configured.

---

# Run the Backend

From the backend folder

```bash
uvicorn app:app --reload
```

Server

```
http://127.0.0.1:8000
```

---

# API Documentation

Swagger UI

```
http://127.0.0.1:8000/docs
```

ReDoc

```
http://127.0.0.1:8000/redoc
```

---

# Example

### Audio

> "Hello, this is Ravi from ABC Traders. I need 20 cement bags."

### Transcript

```
Hello, this is Ravi from ABC Traders. I need 20 cement bags.
```

### AI Output

```json
{
    "intent": "create_order",
    "customer_name": "Ravi",
    "supplier_name": "ABC Traders",
    "product_name": "cement bags",
    "quantity": 20
}
```

---

# Future Enhancements

- Docker Deployment
- CI/CD Pipeline
- Redis Caching
- Celery Background Jobs
- Multi-language Support
- Role-Based Access Control
- Production WhatsApp Business Integration
- Analytics Dashboard
- Unit & Integration Testing
- Cloud Deployment (AWS/Azure/GCP)

---

# License

This project is developed for educational and research purposes.

---

# Author

Monish B From Team Hallocinators

B.E. Computer Science and Engineering (Cyber Security)

Python Backend Developer | AI & LLM Enthusiast