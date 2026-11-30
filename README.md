# REST API Refactoring – Design Patterns

## Description

This project is a REST API developed with Flask and Flask-RESTful. It was originally designed with poor coding practices and limited separation of responsibilities.

As part of the **Software Design Patterns** course, the application was analyzed and refactored to improve its architecture, maintainability, code organization, and functional behavior.

The refactoring focused on applying the following design patterns:

- **Repository Pattern:** Separates data access operations from the application logic.
- **Service Layer Pattern:** Centralizes business logic and separates it from HTTP resources.
- **Decorator Pattern:** Provides reusable authentication and token validation.

The application manages products, categories, and user favorites using JSON files for data persistence.

## Technologies

- Python 3
- Flask
- Flask-RESTful
- JSON
- Postman
- Git and GitHub

## Project Architecture

The application follows a layered structure:

```text
course_desing_patterns/
│
├── endpoints/
│   ├── auth.py
│   ├── products.py
│   ├── categories.py
│   └── favorites.py
│
├── repositories/
│   ├── json_repository.py
│   ├── product_repository.py
│   ├── category_repository.py
│   └── favorite_repository.py
│
├── services/
│   ├── product_service.py
│   ├── category_service.py
│   └── favorite_service.py
│
├── security/
│   └── auth_decorator.py
│
├── docs/
│   ├── INFORME_REFACTORIZACION.md
│   └── evidencias/
│
├── app.py
└── db.json
```

### Design Patterns Applied

**1. Repository Pattern**

The repositories encapsulate data access operations for products, categories, and favorites. The `JsonRepository` class provides reusable JSON reading and writing functionality.

**2. Service Layer Pattern**

The service classes contain the business rules and coordinate operations between HTTP resources and repositories.

**3. Decorator Pattern**

The `@require_token` decorator centralizes authentication validation and protects the API resource methods.

## How to Run

### 1. Install Python

Download and install Python from the [official Python website](https://www.python.org/downloads/).

### 2. Clone the repository

```bash
git clone https://github.com/ferbol2018/course-design-patterns.git
cd course-design-patterns
```

### 3. Create a virtual environment

```powershell
python -m venv .venv
```

### 4. Activate the virtual environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```powershell
pip install Flask Flask-RESTful
```

### 6. Run the application

```powershell
python app.py
```

The API will be available at:

```text
http://127.0.0.1:5000
```

## Authentication

The API uses a simulated authentication mechanism for academic purposes.

### Login

- **Method:** POST
- **Path:** `/auth`

Request body:

```json
{
    "username": "student",
    "password": "desingp"
}
```

The login endpoint returns an authentication token.

For testing purposes, the valid token is:

```text
abcd1234
```

Include the token in the `Authorization` header when accessing protected endpoints:

```text
Authorization: abcd1234
```

**Note:** This is a simulated authentication mechanism and is not intended for production environments.

## API Endpoints

Base URL:

```text
http://127.0.0.1:5000
```

### 1. Products

| Operation | Method | Path | Authentication |
|---|---|---|---|
| Get all products | GET | `/products` | Required |
| Get product by ID | GET | `/products/<productId>` | Required |
| Filter products by category | GET | `/products?category=men` | Required |
| Create product | POST | `/products` | Required |

Create product request:

```json
{
    "name": "New Product",
    "category": "men",
    "price": 9
}
```

### 2. Categories

| Operation | Method | Path | Authentication |
|---|---|---|---|
| Get all categories | GET | `/categories` | Required |
| Get category by ID | GET | `/categories/<categoryId>` | Required |
| Create category | POST | `/categories` | Required |
| Delete category | DELETE | `/categories` | Required |

Create category request:

```json
{
    "name": "electronics"
}
```

Delete category request:

```json
{
    "name": "electronics"
}
```

### 3. Favorites

| Operation | Method | Path | Authentication |
|---|---|---|---|
| Get favorites | GET | `/favorites` | Required |
| Add favorite | POST | `/favorites` | Required |
| Delete favorite | DELETE | `/favorites` | Required |

Add or delete favorite request:

```json
{
    "user_id": 1,
    "product_id": 1
}
```

## Data Persistence

The application uses `db.json` as its data storage file.

It contains the following collections:

- `products`
- `categories`
- `favorites`

The repositories manage the reading and writing operations, avoiding direct file access from the HTTP resources.

## Testing

The API endpoints were tested using **Postman**.

The tests covered:

- Authentication with valid and invalid tokens.
- Access to protected endpoints.
- Product queries, filtering, and creation.
- Category queries, creation, duplicate validation, and deletion.
- Favorite creation, duplicate validation, retrieval, and deletion.
- Data persistence and verification of final application behavior.

## Documentation and Evidence

The project includes a technical report and screenshots documenting the diagnosis, implementation, and testing process.

- **Refactoring report:** `docs/INFORME_REFACTORIZACION.md`
- **Initial state evidence:** `docs/evidencias/01_estado_inicial/`
- **Diagnosis evidence:** `docs/evidencias/02_diagnostico/`
- **Refactoring evidence:** `docs/evidencias/03_refactorizacion/`
- **Final integration tests:** `docs/evidencias/04_pruebas_finales/`

## Repository

GitHub: https://github.com/ferbol2018/course-design-patterns