---
name: api-designer
description: Diseñador automático de APIs RESTful con mejores prácticas, documentación y testing
---

# 🔌 API Designer Skill

## 🎯 Objetivo

Diseñar APIs RESTful profesionales con OpenAPI/Swagger, validación, error handling, testing y documentación automática.

## 🏗️ Plantillas de API

### RESTful API Templates
```
@api-designer "crear API RESTful para gestión de usuarios"
@api-designer "diseñar API CRUD para productos con FastAPI"
@api-designer "crear API de autenticación con JWT"
@api-designer "diseñar API de e-commerce con carrito y pagos"
```

### Microservices APIs
```
@api-designer "crear API Gateway para microservicios"
@api-designer "diseñar API de eventos con Kafka"
@api-designer "crear API de notificaciones push"
@api-designer "diseñar API de archivos con S3"
```

### GraphQL APIs
```
@api-designer "crear API GraphQL para blog"
@api-designer "diseñar API GraphQL con subscriptions"
@api-designer "crear API GraphQL con resolvers tipo-safe"
```

## 📋 Estructura de API Generada

### FastAPI RESTful API
```
api/
├── app/
│   ├── api/
│   │   ├── v1/
│   │   │   ├── endpoints/
│   │   │   │   ├── users.py
│   │   │   │   ├── auth.py
│   │   │   │   ├── products.py
│   │   │   │   └── health.py
│   │   │   ├── dependencies.py
│   │   │   └── router.py
│   │   └── router.py
│   ├── core/
│   │   ├── config.py
│   │   ├── security.py
│   │   ├── database.py
│   │   └── exceptions.py
│   ├── models/
│   │   ├── user.py
│   │   ├── product.py
│   │   └── base.py
│   ├── schemas/
│   │   ├── user.py
│   │   ├── product.py
│   │   └── common.py
│   ├── services/
│   │   ├── user_service.py
│   │   ├── auth_service.py
│   │   └── product_service.py
│   ├── utils/
│   │   ├── pagination.py
│   │   ├── filtering.py
│   │   └── sorting.py
│   └── main.py
├── tests/
│   ├── unit/
│   │   ├── test_users.py
│   │   ├── test_auth.py
│   │   └── test_products.py
│   └── integration/
│       ├── test_api_endpoints.py
│       └── test_workflows.py
├── docs/
│   ├── openapi.json
│   └── api_documentation.md
├── scripts/
│   ├── generate_docs.py
│   └── run_tests.sh
├── requirements.txt
├── requirements-dev.txt
├── alembic.ini
├── .env.example
└── README.md
```

## 🔌 Endpoints Generados

### User Management API
```python
# app/api/v1/endpoints/users.py
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from app.core.database import get_db
from app.schemas.user import UserCreate, UserUpdate, UserResponse, UserList
from app.services.user_service import UserService
from app.utils.pagination import paginate
from app.utils.filtering import apply_filters

router = APIRouter(prefix="/users", tags=["users"])

@router.post("/", response_model=UserResponse, status_code=201)
async def create_user(
    user_data: UserCreate,
    db: Session = Depends(get_db)
) -> UserResponse:
    """Crear nuevo usuario"""
    try:
        user_service = UserService(db)
        user = await user_service.create_user(user_data)
        return user
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")

@router.get("/", response_model=UserList)
async def list_users(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    sort_by: Optional[str] = Query(None),
    order: Optional[str] = Query("asc"),
    filters: Optional[str] = Query(None),
    db: Session = Depends(get_db)
) -> UserList:
    """Listar usuarios con paginación, filtros y ordenamiento"""
    user_service = UserService(db)
    
    # Aplicar filtros
    query = user_service.get_users_query()
    if filters:
        query = apply_filters(query, filters)
    
    # Aplicar ordenamiento
    if sort_by:
        query = user_service.apply_sorting(query, sort_by, order)
    
    # Paginar
    users, total = await paginate(query, skip, limit)
    
    return UserList(
        users=users,
        total=total,
        skip=skip,
        limit=limit
    )

@router.get("/{user_id}", response_model=UserResponse)
async def get_user(
    user_id: str,
    db: Session = Depends(get_db)
) -> UserResponse:
    """Obtener usuario por ID"""
    user_service = UserService(db)
    user = await user_service.get_user_by_id(user_id)
    
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    return user

@router.put("/{user_id}", response_model=UserResponse)
async def update_user(
    user_id: str,
    user_data: UserUpdate,
    db: Session = Depends(get_db)
) -> UserResponse:
    """Actualizar usuario"""
    user_service = UserService(db)
    
    try:
        user = await user_service.update_user(user_id, user_data)
        return user
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")

@router.delete("/{user_id}", status_code=204)
async def delete_user(
    user_id: str,
    db: Session = Depends(get_db)
):
    """Eliminar usuario"""
    user_service = UserService(db)
    
    try:
        await user_service.delete_user(user_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")
```

### Authentication API
```python
# app/api/v1/endpoints/auth.py
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from datetime import timedelta

from app.core.config import settings
from app.core.security import create_access_token, verify_password
from app.schemas.auth import Token, UserLogin, UserRegister
from app.services.auth_service import AuthService
from app.core.database import get_db

router = APIRouter(prefix="/auth", tags=["authentication"])

@router.post("/register", response_model=UserResponse, status_code=201)
async def register(
    user_data: UserRegister,
    db: Session = Depends(get_db)
) -> UserResponse:
    """Registrar nuevo usuario"""
    auth_service = AuthService(db)
    
    try:
        user = await auth_service.register_user(user_data)
        return user
    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

@router.post("/login", response_model=Token)
async def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
) -> Token:
    """Autenticar usuario y retornar token JWT"""
    auth_service = AuthService(db)
    
    try:
        user = await auth_service.authenticate_user(
            form_data.username, 
            form_data.password
        )
        
        access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token = create_access_token(
            data={"sub": user.id}, 
            expires_delta=access_token_expires
        )
        
        return Token(
            access_token=access_token,
            token_type="bearer",
            expires_in=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60
        )
    except ValueError as e:
        raise HTTPException(
            status_code=401,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

@router.post("/refresh", response_model=Token)
async def refresh_token(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> Token:
    """Refrescar token JWT"""
    auth_service = AuthService(db)
    
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": current_user.id}, 
        expires_delta=access_token_expires
    )
    
    return Token(
        access_token=access_token,
        token_type="bearer",
        expires_in=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60
    )
```

## 📝 Schemas Pydantic

### User Schemas
```python
# app/schemas/user.py
from pydantic import BaseModel, EmailStr, validator
from typing import Optional
from datetime import datetime

class UserBase(BaseModel):
    email: EmailStr
    username: str
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    is_active: bool = True

class UserCreate(UserBase):
    password: str
    
    @validator('password')
    def validate_password(cls, v):
        if len(v) < 8:
            raise ValueError('Password must be at least 8 characters long')
        return v

class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    username: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    is_active: Optional[bool] = None

class UserResponse(UserBase):
    id: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

class UserList(BaseModel):
    users: List[UserResponse]
    total: int
    skip: int
    limit: int
```

### Common Schemas
```python
# app/schemas/common.py
from pydantic import BaseModel
from typing import Generic, TypeVar, List, Optional

T = TypeVar('T')

class PaginatedResponse(BaseModel, Generic[T]):
    items: List[T]
    total: int
    page: int
    size: int
    pages: int

class ErrorResponse(BaseModel):
    error: str
    message: str
    details: Optional[dict] = None

class SuccessResponse(BaseModel):
    success: bool
    message: str
    data: Optional[dict] = None
```

## 🔍 Validación y Error Handling

### Custom Exceptions
```python
# app/core/exceptions.py
from fastapi import HTTPException

class NotFoundException(HTTPException):
    def __init__(self, resource: str):
        super().__init__(
            status_code=404,
            detail=f"{resource} not found"
        )

class BadRequestException(HTTPException):
    def __init__(self, message: str):
        super().__init__(
            status_code=400,
            detail=message
        )

class UnauthorizedException(HTTPException):
    def __init__(self, message: str = "Unauthorized"):
        super().__init__(
            status_code=401,
            detail=message,
            headers={"WWW-Authenticate": "Bearer"},
        )

class ForbiddenException(HTTPException):
    def __init__(self, message: str = "Forbidden"):
        super().__init__(
            status_code=403,
            detail=message
        )

class InternalServerErrorException(HTTPException):
    def __init__(self, message: str = "Internal server error"):
        super().__init__(
            status_code=500,
            detail=message
        )
```

### Validation Middleware
```python
# app/core/validation.py
from fastapi import Request, HTTPException
from starlette.middleware.base import BaseHTTPMiddleware
import json

class ValidationMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        # Validar Content-Type para POST/PUT
        if request.method in ["POST", "PUT", "PATCH"]:
            content_type = request.headers.get("content-type", "")
            
            if not content_type.startswith("application/json"):
                raise HTTPException(
                    status_code=415,
                    detail="Unsupported Media Type"
                )
        
        response = await call_next(request)
        return response
```

## 📚 OpenAPI Documentation

### Enhanced OpenAPI Configuration
```python
# app/main.py
from fastapi import FastAPI
from fastapi.openapi.docs import get_swagger_ui_html
from fastapi.openapi.utils import get_openapi

app = FastAPI(
    title="My API",
    description="Professional RESTful API with comprehensive features",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json"
)

def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema
    
    openapi_schema = get_openapi(
        title="My API",
        version="1.0.0",
        description="""
        ## Features
        
        - **Authentication**: JWT-based authentication
        - **Pagination**: Consistent pagination across all endpoints
        - **Filtering**: Dynamic filtering capabilities
        - **Sorting**: Configurable sorting options
        - **Error Handling**: Comprehensive error responses
        - **Rate Limiting**: Built-in rate limiting
        - **CORS**: Configurable CORS policies
        
        ## Authentication
        
        Most endpoints require authentication. Include the JWT token in the Authorization header:
        
        ```
        Authorization: Bearer <your_jwt_token>
        ```
        
        ## Pagination
        
        List endpoints support pagination:
        
        - `skip`: Number of items to skip (default: 0)
        - `limit`: Maximum number of items to return (default: 100, max: 1000)
        
        ## Filtering
        
        Filter endpoints using query parameters:
        
        - `filters`: JSON-encoded filter criteria
        - Example: `filters={"status":"active","role":"user"}`
        
        ## Sorting
        
        Sort results using:
        
        - `sort_by`: Field to sort by
        - `order`: Sort order (`asc` or `desc`)
        """,
        routes=app.routes,
    )
    
    # Add security schemes
    openapi_schema["components"]["securitySchemes"] = {
        "BearerAuth": {
            "type": "http",
            "scheme": "bearer",
            "bearerFormat": "JWT"
        }
    }
    
    app.openapi_schema = openapi_schema
    return app.openapi_schema

app.openapi = custom_openapi
```

## 🧪 Testing Automático

### Unit Tests
```python
# tests/unit/test_users.py
import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.main import app
from app.core.database import get_db
from app.schemas.user import UserCreate

client = TestClient(app)

class TestUserEndpoints:
    def test_create_user(self, db_session: Session):
        user_data = {
            "email": "test@example.com",
            "username": "testuser",
            "password": "securepassword123",
            "first_name": "Test",
            "last_name": "User"
        }
        
        response = client.post("/api/v1/users/", json=user_data)
        
        assert response.status_code == 201
        data = response.json()
        assert data["email"] == user_data["email"]
        assert data["username"] == user_data["username"]
        assert "id" in data
        assert "password" not in data
    
    def test_create_user_invalid_email(self):
        user_data = {
            "email": "invalid-email",
            "username": "testuser",
            "password": "securepassword123"
        }
        
        response = client.post("/api/v1/users/", json=user_data)
        
        assert response.status_code == 422
    
    def test_get_user(self, db_session: Session):
        # First create a user
        user_data = {
            "email": "test@example.com",
            "username": "testuser",
            "password": "securepassword123"
        }
        
        create_response = client.post("/api/v1/users/", json=user_data)
        user_id = create_response.json()["id"]
        
        # Then get the user
        response = client.get(f"/api/v1/users/{user_id}")
        
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == user_id
    
    def test_get_nonexistent_user(self):
        response = client.get("/api/v1/users/nonexistent-id")
        
        assert response.status_code == 404
        assert "not found" in response.json()["detail"].lower()
```

### Integration Tests
```python
# tests/integration/test_workflows.py
import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

class TestUserWorkflows:
    def test_complete_user_lifecycle(self):
        # 1. Create user
        user_data = {
            "email": "workflow@example.com",
            "username": "workflowuser",
            "password": "securepassword123",
            "first_name": "Workflow",
            "last_name": "User"
        }
        
        create_response = client.post("/api/v1/users/", json=user_data)
        assert create_response.status_code == 201
        user = create_response.json()
        user_id = user["id"]
        
        # 2. Get user
        get_response = client.get(f"/api/v1/users/{user_id}")
        assert get_response.status_code == 200
        assert get_response.json()["id"] == user_id
        
        # 3. Update user
        update_data = {
            "first_name": "Updated",
            "last_name": "User"
        }
        
        update_response = client.put(f"/api/v1/users/{user_id}", json=update_data)
        assert update_response.status_code == 200
        updated_user = update_response.json()
        assert updated_user["first_name"] == "Updated"
        
        # 4. Delete user
        delete_response = client.delete(f"/api/v1/users/{user_id}")
        assert delete_response.status_code == 204
        
        # 5. Verify deletion
        get_deleted_response = client.get(f"/api/v1/users/{user_id}")
        assert get_deleted_response.status_code == 404
```

## 🚀 Uso del Skill

### Para Nueva API
```
@api-designer "crear API RESTful para gestión de productos con FastAPI"
```

**Genera automáticamente:**
- Endpoints CRUD completos
- Schemas Pydantic con validación
- Error handling personalizado
- Testing unitario e integración
- Documentación OpenAPI
- Middleware de validación

### Para API Compleja
```
@api-designer "diseñar API de e-commerce con usuarios, productos, pedidos y pagos"
```

**Genera automáticamente:**
- Múltiples endpoints relacionados
- Relaciones entre modelos
- Workflows complejos
- Testing de integración
- Documentación completa

### Para Microservicios
```
@api-designer "crear API Gateway para microservicios con autenticación centralizada"
```

**Genera automáticamente:**
- Gateway pattern
- Service discovery
- Centralized auth
- Rate limiting
- Circuit breaker

---

**Con este skill, cada API que crees será profesional, completa y con mejores prácticas integradas.**
