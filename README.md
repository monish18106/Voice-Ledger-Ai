# VoiceLedger AI

**AI-Powered Voice ERP System** — Upload audio recordings of business conversations, and let AI automatically create orders, register customers, manage inventory, and run your entire back-office.

VoiceLedger AI is a full-stack ERP application that converts spoken business conversations into structured database records. Upload an audio file, the system transcribes it via **Sarvam AI**, extracts business intent using **Groq LLM**, and executes the corresponding ERP operation — all automatically. Business owners can also query their data using natural language through the **Owner AI Assistant**.

---

## How It Works & workflow

```
┌─────────────────────────────────────────────────────────────┐
│                    AUDIO PROCESSING PIPELINE                │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│   Audio File Upload                                         │
│         │                                                   │
│         ▼                                                   │
│   Sarvam AI (Speech-to-Text)                                │
│         │                                                   │
│         ▼                                                   │
│   Transcript                                                │
│         │                                                   │
│         ▼                                                   │
│   Groq LLM (Intent Extraction)                              │
│         │                                                   │
│         ▼                                                   │
│   Business Engine ──► Route to Service                      │
│         │                                                   │
│    ┌────┼────┬────────┬──────────┐                           │
│    ▼    ▼    ▼        ▼          ▼                           │
│  Order Customer Supplier Product Inventory                  │
│    │    │    │        │          │                           │
│    └────┴────┴────────┴──────────┘                           │
│                  │                                           │
│                  ▼                                           │
│            PostgreSQL                                       │
│                  │                                           │
│                  ▼                                           │
│         Dashboard + Frontend                                │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

```
┌─────────────────────────────────────────────────────────────┐
│                   OWNER QUERY PIPELINE                      │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│   Natural Language Question                                 │
│         │                                                   │
│         ▼                                                   │
│   Groq LLM (Intent Classification)                          │
│         │                                                   │
│         ▼                                                   │
│   Query Engine ──► Route to Query Service                   │
│         │                                                   │
│    ┌────┼────┬──────────┬────────────┐                       │
│    ▼    ▼    ▼          ▼            ▼                       │
│  Orders Stock Customers Suppliers Low-Stock                 │
│    │    │    │          │            │                       │
│    └────┴────┴──────────┴────────────┘                       │
│                  │                                           │
│                  ▼                                           │
│          Natural Language Answer                            │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## Features

### AI-Powered Automation

| Feature | Description |
|---|---|
| **Audio Upload & Processing** | Upload `.mp3`, `.wav`, `.ogg`, `.m4a` business recordings |
| **Speech-to-Text** | Sarvam AI `saaras:v3` model with `en-IN` language support |
| **Intent Extraction** | Groq LLM extracts structured business data from transcripts |
| **Auto Order Creation** | Automatically creates orders with customer, product, and quantity |
| **Auto Customer Registration** | Creates or identifies customers from conversation |
| **Auto Supplier Registration** | Creates or identifies suppliers from conversation |
| **Owner AI Assistant** | Natural language queries about business data (chat interface) |

### Supported AI Intents

**Audio Pipeline Intents** (extracted from business conversations):

| Intent | Action |
|---|---|
| `create_order` | Creates customer + supplier + order with line items |
| `create_customer` | Registers a new customer |
| `create_supplier` | Registers a new supplier |
| `inventory_update` | Updates inventory levels |
| `create_transaction` | Records a financial transaction |
| `create_return` | Processes a product return |
| `owner_query` | Business analytics question |

**Owner Query Intents** (from natural language questions):

| Intent | Example Question |
|---|---|
| `today_orders` | "How many orders today?" |
| `inventory_status` | "How many cement bags are left?" |
| `low_stock` | "Which products are running low?" |
| `customer_list` | "Show all customers" |
| `supplier_list` | "Show all suppliers" |

### ERP Modules

- **Dashboard** — KPI cards, order status chart (Chart.js), recent orders, recent transactions, low stock alerts
- **Audio Upload** — Upload audio files, view transcript, detected intent, and business result
- **Customer Management** — List, create, update customers
- **Product Management** — List, create, update, delete products with supplier linkage
- **Inventory Management** — Stock levels, add stock, update reorder levels, warehouse locations
- **Order Management** — List orders, update order status (pending → confirmed → completed → cancelled)
- **Transaction Management** — View all inventory transactions
- **Supplier Management** — List suppliers
- **Communication History** — Log of all processed audio uploads with AI status and results
- **Audit Logs** — System-wide audit trail of all database changes
- **Owner AI Assistant** — Chat-based natural language business query interface

---

## Technology Stack

| Layer | Technology |
|---|---|
| **Backend Framework** | Python 3.x, FastAPI |
| **ORM** | SQLAlchemy 2.0 |
| **Database** | PostgreSQL |
| **AI — Speech-to-Text** | Sarvam AI (`sarvamai` SDK, `saaras:v3` model) |
| **AI — LLM** | Groq (`groq` SDK, `openai/gpt-oss-20b` model) |
| **Validation** | Pydantic v2, Pydantic Settings |
| **Auth** | JWT (PyJWT), Passlib + BCrypt |
| **Logging** | Loguru |
| **Migrations** | Alembic |
| **Server** | Uvicorn |
| **Frontend** | HTML5, CSS, JavaScript, Bootstrap 5.3, Chart.js |

---

## Project Structure

```
VoiceLedger-AI/
│
├── backend/
│   ├── app.py                          # FastAPI application entry point
│   ├── .env                            # Environment variables (gitignored)
│   ├── .env.example                    # Environment template
│   │
│   ├── config/
│   │   ├── settings.py                 # Pydantic Settings configuration
│   │   └── logging.py                  # Loguru logging setup
│   │
│   ├── database/
│   │   ├── base.py                     # SQLAlchemy declarative Base
│   │   ├── database.py                 # Engine creation
│   │   ├── session.py                  # DB session dependency (get_db)
│   │   ├── crud_calls.py              # Low-level CRUD helpers
│   │   └── __init__.py                 # Database initialization (create_all)
│   │
│   ├── models/                         # SQLAlchemy ORM models
│   │   ├── user.py                     # User (owner/manager/employee roles)
│   │   ├── customer.py                 # Customer
│   │   ├── supplier.py                 # Supplier
│   │   ├── product.py                  # Product (linked to supplier)
│   │   ├── inventory.py                # Inventory (1:1 with product)
│   │   ├── order.py                    # Order (linked to customer)
│   │   ├── order_item.py              # Order line items
│   │   ├── transaction.py             # Inventory transactions
│   │   ├── return_.py                  # Product returns
│   │   ├── call.py                     # Call records
│   │   ├── audit_log.py               # Audit trail
│   │   ├── communication_history.py   # Communication log (audio uploads)
│   │   └── enums.py                    # All enums (OrderStatus, etc.)
│   │
│   ├── schemas/                        # Pydantic request/response schemas
│   │   ├── ai_schema.py               # AIResponse (LLM output schema)
│   │   ├── query_intent.py            # QueryIntent (owner query classification)
│   │   ├── owner_query.py             # OwnerQuery request
│   │   ├── owner_response.py          # OwnerResponse
│   │   ├── transcript.py              # Transcript (STT output)
│   │   ├── upload_response.py         # Upload response
│   │   ├── dashboard.py               # Dashboard KPI schemas
│   │   ├── dashboard_response.py      # Dashboard response schemas
│   │   ├── product_create.py          # Product creation request
│   │   ├── product_update.py          # Product update request
│   │   ├── product_response.py        # Product response
│   │   ├── customer_create.py         # Customer creation request
│   │   ├── customer_update.py         # Customer update request
│   │   ├── customer_response.py       # Customer response
│   │   ├── order_response.py          # Order response
│   │   ├── order_status_update.py     # Order status update request
│   │   ├── inventory_response.py      # Inventory response
│   │   ├── inventory_update.py        # Inventory update request
│   │   ├── stock_update.py            # Stock quantity update
│   │   ├── supplier_response.py       # Supplier response
│   │   ├── transaction_response.py    # Transaction response
│   │   ├── audit_response.py          # Audit log response
│   │   └── communication_response.py  # Communication history response
│   │
│   ├── services/                       # Business logic layer
│   │   ├── pipeline_service.py        # Core audio processing pipeline
│   │   ├── ai_service.py              # Groq LLM intent extraction
│   │   ├── sarvam_service.py          # Sarvam AI speech-to-text
│   │   ├── business_engine.py         # Routes AI intents to services
│   │   ├── query_engine.py            # Routes owner queries to data
│   │   ├── owner_ai_service.py        # Groq LLM query classification
│   │   ├── query_service.py           # Database queries for owner AI
│   │   ├── customer_service.py        # Customer CRUD + AI auto-create
│   │   ├── customer_query_service.py  # Customer list queries
│   │   ├── supplier_service.py        # Supplier CRUD + AI auto-create
│   │   ├── supplier_query_service.py  # Supplier list queries
│   │   ├── product_service.py         # Product CRUD operations
│   │   ├── product_query_service.py   # Product list queries
│   │   ├── order_service.py           # Order creation (from AI pipeline)
│   │   ├── order_query_service.py     # Order list queries
│   │   ├── order_status_service.py    # Order status updates
│   │   ├── inventory_service.py       # Inventory management
│   │   ├── inventory_query_service.py # Inventory list queries
│   │   ├── transaction_service.py     # Transaction recording
│   │   ├── transaction_query_service.py # Transaction list queries
│   │   ├── dashboard_service.py       # Dashboard KPI aggregation
│   │   ├── dashboard_query_service.py # Dashboard analytics queries
│   │   ├── audit_service.py           # Audit log recording
│   │   ├── audit_query_service.py     # Audit log queries
│   │   └── communication_service.py   # Communication history tracking
│   │
│   ├── routes/                         # FastAPI route handlers
│   │   ├── process_audio.py           # POST /process-audio/ (upload + pipeline)
│   │   ├── owner.py                    # POST /owner/query (AI assistant)
│   │   ├── dashboard.py               # GET /dashboard (KPIs + analytics)
│   │   ├── customers.py               # CRUD /customers
│   │   ├── products.py                # CRUD /products
│   │   ├── inventory.py               # CRUD /inventory
│   │   ├── orders.py                  # GET /orders, PUT /orders/{id}/status
│   │   ├── transactions.py            # GET /transactions
│   │   ├── suppliers.py               # GET /suppliers
│   │   ├── communication.py           # GET /communications
│   │   └── audit.py                   # GET /audit
│   │
│   ├── prompts/
│   │   ├── business_prompt.py         # System prompt for business intent LLM
│   │   └── query_prompt.txt           # System prompt for owner query LLM
│   │
│   ├── utils/
│   │   ├── file_manager.py            # File handling utilities
│   │   └── order_number.py            # Order number generation
│   │
│   ├── uploads/                        # Temporary audio file storage
│   ├── logs/                           # Application log files
│   ├── middleware/                     # Middleware (placeholder)
│   ├── exceptions/                    # Custom exceptions (placeholder)
│   └── dependencies/                  # FastAPI dependencies (placeholder)
│
├── database/
│   ├── schema.sql                      # Full PostgreSQL schema (14 tables)
│   ├── indexes.sql                     # Performance indexes
│   ├── triggers.sql                    # Database triggers
│   ├── views.sql                       # Database views
│   ├── seed.sql                        # Seed data
│   ├── constraints.sql                # Additional constraints
│   └── er_diagram.md                  # Entity-Relationship diagram
│
├── frontend/
│   ├── index.html                      # Dashboard page
│   ├── upload.html                     # Audio upload page
│   ├── customers.html                  # Customer management page
│   ├── products.html                   # Product management page
│   ├── inventory.html                  # Inventory management page
│   ├── orders.html                     # Order management page
│   ├── transactions.html              # Transaction history page
│   ├── owner.html                      # Owner AI assistant (chat UI)
│   ├── audit.html                      # Audit logs page
│   ├── communication.html             # Communication history page
│   │
│   ├── components/
│   │   ├── sidebar.html               # Navigation sidebar
│   │   └── navbar.html                # Top navigation bar
│   │
│   ├── css/
│   │   └── style.css                  # Custom styles
│   │
│   ├── js/
│   │   ├── config.js                  # API base URL configuration
│   │   ├── api.js                     # HTTP client (GET, POST, PUT, DELETE, uploadAudio)
│   │   ├── common.js                  # Shared utilities (loadComponent)
│   │   ├── dashboard.js               # Dashboard data loading + Chart.js
│   │   ├── upload.js                  # Audio upload handler
│   │   ├── owner.js                   # Owner AI chat handler
│   │   ├── customers.js              # Customer CRUD UI logic
│   │   ├── products.js               # Product CRUD UI logic
│   │   ├── inventory.js              # Inventory management UI logic
│   │   ├── orders.js                 # Order listing + status updates
│   │   ├── transactions.js           # Transaction listing
│   │   ├── audit.js                  # Audit log listing
│   │   └── communication.js          # Communication history listing
│   │
│   └── assests/                       # Static assets
│
├── docs/                              # Documentation (empty)
├── requirements.txt                   # Python dependencies
├── .gitignore
└── README.md
```

---

## API Endpoints

### Audio Processing

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/process-audio/` | Upload audio file → transcribe → extract intent → execute business logic |

### Owner AI Assistant

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/owner/query` | Natural language business question → AI-powered answer |

### Dashboard

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/dashboard` | KPI summary (today's orders, customers, suppliers, products, inventory, transactions) |
| `GET` | `/dashboard/recent-orders` | Last 5 orders |
| `GET` | `/dashboard/recent-transactions` | Last 5 transactions |
| `GET` | `/dashboard/low-stock` | Products below minimum stock level |
| `GET` | `/dashboard/analytics` | Order status distribution |

### Customers

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/customers` | List all customers |
| `POST` | `/customers` | Create a customer |
| `PUT` | `/customers/{id}` | Update a customer |

### Products

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/products` | List all products |
| `POST` | `/products` | Create a product |
| `PUT` | `/products/{id}` | Update a product |
| `DELETE` | `/products/{id}` | Delete a product |

### Inventory

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/inventory` | List all inventory |
| `PUT` | `/inventory/{product_id}/stock` | Add stock quantity |
| `PUT` | `/inventory/{product_id}` | Update minimum stock, reorder level, warehouse location |
| `DELETE` | `/inventory/{product_id}` | Delete inventory record |

### Orders

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/orders` | List all orders |
| `PUT` | `/orders/{id}/status` | Update order status |

### Transactions

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/transactions` | List all transactions |

### Suppliers

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/suppliers` | List all suppliers |

### Communication History

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/communications` | List all processed audio entries with AI status |

### Audit Logs

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/audit` | List all audit log entries |

### System

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Welcome message + version |
| `GET` | `/health` | Health check |

---

## Database Schema

14 tables across the full ERP domain:

| Table | Description |
|---|---|
| `users` | System users with roles (owner, manager, employee) |
| `customers` | Customer records (name, phone, email, address) |
| `suppliers` | Supplier records |
| `products` | Product catalog linked to suppliers (SKU, pricing, units) |
| `inventory` | Stock levels per product (quantity, min stock, reorder level, warehouse) |
| `orders` | Customer orders with status tracking |
| `order_items` | Line items per order (product, quantity, unit price) |
| `returns` | Product returns linked to orders |
| `transactions` | Inventory movement records (purchase, sale, return, adjustment) |
| `audit_logs` | Full audit trail (user, action, table, old/new values as JSONB) |
| `calls` | Call records (legacy — provider, transcript, duration) |
| `communication_history` | Audio upload processing log (source, transcript, AI status, AI response) |

Custom PostgreSQL enums:
- `user_role` — owner, manager, employee
- `order_status` — pending, confirmed, completed, cancelled
- `return_status` — requested, approved, rejected, completed
- `transaction_type` — purchase, sale, return, adjustment, manual_update
- `call_status` — initiated, ringing, answered, completed, missed, failed
- `communication_source` — audio_upload, whatsapp, voice_call
- `ai_processing_status` — pending, processing, success, failed, ignored

---

## Backend Architecture

### Service Layer Pattern

The backend uses a **clean service layer architecture** where each concern is separated:

```
Route (HTTP Handler)
  └─► Service (Business Logic)
       └─► Model (Database ORM)
            └─► PostgreSQL
```

### Core Services

| Service | Role |
|---|---|
| **PipelineService** | Orchestrates the full audio processing pipeline (STT → LLM → Business Engine → DB) |
| **SarvamService** | Wraps Sarvam AI SDK for speech-to-text transcription |
| **AIService** | Sends transcript to Groq LLM, parses structured JSON response |
| **BusinessEngine** | Pattern-matches AI intent and routes to the correct domain service |
| **QueryEngine** | Pattern-matches owner query intent and executes database queries |
| **OwnerAIService** | Sends owner questions to Groq LLM for intent classification |
| **QueryService** | Executes SQLAlchemy queries for owner AI (today's orders, stock, etc.) |
| **CommunicationService** | Logs every audio processing attempt with status tracking |

### Domain Services

| Service | Operations |
|---|---|
| **CustomerService** | `get_or_create_customer`, `create_customer_manual`, `update_customer` |
| **SupplierService** | `get_or_create_supplier` |
| **ProductService** | `create_product`, `update_product`, `delete_product`, `get_by_name` |
| **OrderService** | `create_order` (with order items, inventory deduction, transaction recording) |
| **OrderStatusService** | `update_status` |
| **InventoryService** | `add_stock`, `update_inventory`, `delete_inventory` |
| **TransactionService** | Record inventory movements |
| **DashboardService** | Aggregate KPIs, recent orders/transactions, low stock, order status chart |
| **AuditService** | Record audit log entries |

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/monish18106/Voice-Ledger-Ai.git
cd Voice-Ledger-Ai
```

### 2. Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment

Copy the example environment file and fill in your credentials:

```bash
cp backend/.env.example backend/.env
```

Required environment variables:

```env
# Application
APP_NAME=VoiceLedger AI
APP_VERSION=1.0.0
APP_ENV=development
DEBUG=True

# Server
HOST=127.0.0.1
PORT=8000

# Database
DATABASE_URL=postgresql://postgres:your_password@localhost:5432/voice_ledger

# AI — Groq LLM
LLM_PROVIDER=groq
GROQ_API_KEY=your_groq_api_key
LLM_MODEL=openai/gpt-oss-20b

# AI — Sarvam Speech-to-Text
SARVAM_API_KEY=your_sarvam_api_key

# Security
SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60

# System
SYSTEM_USER_ID=your_system_user_id

# WhatsApp (legacy — can be left empty)
WHATSAPP_API_VERSION=v25.0
WHATSAPP_ACCESS_TOKEN=
WHATSAPP_PHONE_NUMBER_ID=
WHATSAPP_VERIFY_TOKEN=
```

> **Tip:** If you face environment config issues, try placing `.env` inside the `backend/config/` folder.

### 5. Setup Database

Create a PostgreSQL database:

```sql
CREATE DATABASE voice_ledger;
```

Run the schema scripts from the `database/` folder, or let SQLAlchemy auto-create tables on startup.

### 6. Run the Backend

```bash
cd backend
uvicorn app:app --reload
```

Server starts at: `http://127.0.0.1:8000`

### 7. Run the Frontend

Open the `frontend/` folder with a local HTTP server (e.g., VS Code Live Server on port 5500):

```
http://localhost:5500
```

> The backend CORS is configured for `http://localhost:5500` and `http://127.0.0.1:5500`.

---

## API Documentation

| Interface | URL |
|---|---|
| Swagger UI | `http://127.0.0.1:8000/docs` |
| ReDoc | `http://127.0.0.1:8000/redoc` |

---

## Example Usage

### Audio Upload Flow

**1. Record or obtain a business conversation audio file:**

> *"Hello, this is Ravi from ABC Traders. I need 20 bags of cement."*

**2. Upload via the Audio Upload page or API:**

```bash
curl -X POST http://127.0.0.1:8000/process-audio/ \
  -F "file=@recording.mp3"
```

**3. System processes automatically:**

| Step | Output |
|---|---|
| **Sarvam AI** | `"Hello, this is Ravi from ABC Traders. I need 20 bags of cement."` |
| **Groq LLM** | `{"intent": "create_order", "customer_name": "Ravi", "supplier_name": "ABC Traders", "product_name": "cement bags", "quantity": 20}` |
| **Business Engine** | Customer created/found → Supplier created/found → Order created with line items |

**4. API Response:**

```json
{
  "success": true,
  "transcript": "Hello, this is Ravi from ABC Traders. I need 20 bags of cement.",
  "intent": "create_order",
  "analysis": {
    "intent": "create_order",
    "customer_name": "Ravi",
    "supplier_name": "ABC Traders",
    "product_name": "cement bags",
    "quantity": 20
  },
  "result": {
    "success": true,
    "order": {
      "id": "...",
      "order_number": "ORD-...",
      "customer": "Ravi",
      "product": "cement bags",
      "quantity": 20,
      "total_amount": 6000.00,
      "status": "pending"
    }
  }
}
```

### Owner AI Query Flow

**Ask a natural language question:**

```bash
curl -X POST http://127.0.0.1:8000/owner/query \
  -H "Content-Type: application/json" \
  -d '{"question": "How many orders today?"}'
```

**Response:**

```json
{
  "intent": "today_orders",
  "answer": "You received 5 orders today."
}
```

---

## Frontend Pages

| Page | File | Description |
|---|---|---|
| Dashboard | `index.html` | KPI cards, order status chart, recent orders & transactions, low stock alerts |
| Audio Upload | `upload.html` | File picker for audio → shows transcript, intent, and business result |
| Customers | `customers.html` | Customer table with create and edit modals |
| Products | `products.html` | Product table with full CRUD modals |
| Inventory | `inventory.html` | Stock levels with add stock and update settings |
| Orders | `orders.html` | Order listing with status update |
| Transactions | `transactions.html` | Transaction history table |
| Owner AI | `owner.html` | Chat interface for natural language business queries |
| Audit Logs | `audit.html` | System audit trail table |
| Communication | `communication.html` | History of all audio processing with AI status |

---

## Key Dependencies

| Package | Purpose |
|---|---|
| `fastapi` | Web framework |
| `uvicorn` | ASGI server |
| `sqlalchemy` | ORM |
| `psycopg2-binary` | PostgreSQL driver |
| `pydantic` | Data validation |
| `pydantic-settings` | Environment configuration |
| `groq` | Groq LLM SDK |
| `sarvamai` | Sarvam AI Speech-to-Text SDK |
| `python-multipart` | File upload support |
| `loguru` | Structured logging |
| `alembic` | Database migrations |
| `python-jose` / `PyJWT` | JWT authentication |
| `passlib` / `bcrypt` | Password hashing |

---

## Future Enhancements

- Docker & Docker Compose deployment
- CI/CD pipeline
- Redis caching layer
- Celery background job processing
- Multi-language audio support
- Role-Based Access Control (RBAC) enforcement
- Analytics dashboard with charts and reports
- Comprehensive unit & integration tests
- Cloud deployment (AWS / Azure / GCP)
- Mobile-responsive frontend redesign

---

## License

This project is developed for educational and research purposes.

---

## Author

**Monish B** — Team Hallocinators

B.E. Computer Science and Engineering (Cyber Security)

Python Backend Developer | AI & LLM Enthusiast