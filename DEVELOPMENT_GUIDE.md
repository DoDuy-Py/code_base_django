"""
DEVELOPMENT_GUIDE.md - Hướng dẫn phát triển chi tiết
"""

# Hướng dẫn Phát triển Django Backend

## Table of Contents
1. [Setup Development Environment](#setup)
2. [Creating New Features](#creating-features)
3. [Code Style & Standards](#code-style)
4. [Testing Guidelines](#testing)
5. [Deployment](#deployment)
6. [Troubleshooting](#troubleshooting)

## Setup Development Environment {#setup}

### 1. Prerequisites
```bash
Python 3.9+ 
PostgreSQL 12+
Redis 6+
```

### 2. Initial Setup
```bash
# Clone repository
cd /home/ubuntu/Documents/code_base_django

# Create virtual environment
python -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env

# Edit .env with your settings
nano .env

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Run development server
python manage.py runserver

# Visit http://localhost:8000
```

### 3. Docker Setup (Optional)
```bash
# Build image
docker build -t django-app .

# Run container
docker run -p 8000:8000 django-app

# Run with PostgreSQL
docker-compose up
```

## Creating New Features {#creating-features}

### Step 1: Create Django App

```bash
# Create app structure
mkdir -p src/apps/products
mkdir src/apps/products/migrations
touch src/apps/products/__init__.py
touch src/apps/products/migrations/__init__.py
```

### Step 2: Define Models

**File: `src/apps/products/models.py`**
```python
from django.db import models
from src.shared.models import UUIDModel

class Product(UUIDModel):
    """Product model."""
    
    name = models.CharField(max_length=255)
    slug = models.SlugField(unique=True, db_index=True)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        db_table = 'products'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['slug']),
            models.Index(fields=['is_active', '-created_at']),
        ]
    
    def __str__(self):
        return self.name
```

### Step 3: Create Serializers

**File: `src/apps/products/serializers.py`**
```python
from rest_framework import serializers
from src.shared.serializers import BaseSerializer
from src.apps.products.models import Product

class ProductSerializer(BaseSerializer):
    """Product serializer."""
    
    class Meta(BaseSerializer.Meta):
        model = Product
        fields = BaseSerializer.Meta.fields + [
            'name', 'slug', 'description', 'price', 'stock', 'is_active'
        ]

class ProductCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating products."""
    
    class Meta:
        model = Product
        fields = ['name', 'slug', 'description', 'price', 'stock']
    
    def validate_slug(self, value):
        if Product.objects.filter(slug=value).exists():
            raise serializers.ValidationError("Slug already exists")
        return value
```

### Step 4: Create Repository

**File: `src/apps/products/repositories.py`**
```python
from src.shared.repositories import Repository
from src.apps.products.models import Product

class ProductRepository(Repository):
    """Repository for Product operations."""
    
    def __init__(self):
        super().__init__(Product)
    
    def get_active_products(self):
        """Get all active products."""
        return self.filter(is_active=True)
    
    def get_by_slug(self, slug: str):
        """Get product by slug."""
        return self.filter(slug=slug).first()
    
    def search(self, query: str):
        """Search products by name or description."""
        from django.db.models import Q
        return self.model.objects.filter(
            Q(name__icontains=query) | Q(description__icontains=query)
        )
```

### Step 5: Create Service

**File: `src/apps/products/services.py`**
```python
from typing import Dict, List
from src.shared.services import Service
from src.shared.exceptions import ResourceNotFoundException, ValidationException
from src.apps.products.repositories import ProductRepository
from src.apps.products.models import Product

class ProductService(Service):
    """Service for product business logic."""
    
    def __init__(self):
        self.repository = ProductRepository()
    
    def get_product_by_slug(self, slug: str) -> Dict:
        """Get product by slug."""
        product = self.repository.get_by_slug(slug)
        if not product:
            raise ResourceNotFoundException(f"Product with slug '{slug}' not found")
        return self._serialize(product)
    
    def get_active_products(self) -> List[Dict]:
        """Get all active products."""
        products = self.repository.get_active_products()
        return [self._serialize(p) for p in products]
    
    def search_products(self, query: str) -> List[Dict]:
        """Search products."""
        if len(query) < 2:
            raise ValidationException("Search query must be at least 2 characters")
        
        products = self.repository.search(query)
        return [self._serialize(p) for p in products]
    
    def _serialize(self, product: Product) -> Dict:
        """Serialize product."""
        return {
            'id': product.id,
            'name': product.name,
            'slug': product.slug,
            'description': product.description,
            'price': str(product.price),
            'stock': product.stock,
            'is_active': product.is_active,
            'created_at': product.created_at,
            'updated_at': product.updated_at,
        }
```

### Step 6: Create ViewSet

**File: `src/apps/products/views.py`**
```python
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated

from src.apps.products.models import Product
from src.apps.products.serializers import ProductSerializer, ProductCreateSerializer
from src.apps.products.services import ProductService
from src.shared.exceptions import ResourceNotFoundException

class ProductViewSet(viewsets.ModelViewSet):
    """ViewSet for product management."""
    
    queryset = Product.objects.filter(is_active=True)
    serializer_class = ProductSerializer
    permission_classes = [AllowAny]
    filterset_fields = ['is_active', 'price']
    search_fields = ['name', 'slug']
    ordering_fields = ['created_at', 'price']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.service = ProductService()
    
    def get_serializer_class(self):
        if self.action == 'create':
            return ProductCreateSerializer
        return ProductSerializer
    
    def get_permissions(self):
        if self.action in ['create', 'update', 'destroy']:
            return [IsAuthenticated()]
        return super().get_permissions()
    
    @action(detail=False, methods=['get'])
    def search(self, request):
        """Search products."""
        query = request.query_params.get('q', '')
        try:
            products = self.service.search_products(query)
            return Response(products)
        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )
    
    @action(detail=True, methods=['get'])
    def by_slug(self, request, pk=None):
        """Get product by slug."""
        try:
            product = self.service.get_product_by_slug(pk)
            return Response(product)
        except ResourceNotFoundException as e:
            return Response(
                {'error': e.code},
                status=status.HTTP_404_NOT_FOUND
            )
```

### Step 7: Create URLs

**File: `src/apps/products/urls.py`**
```python
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from src.apps.products.views import ProductViewSet

router = DefaultRouter()
router.register(r'', ProductViewSet, basename='product')

urlpatterns = [
    path('', include(router.urls)),
]
```

### Step 8: Register App

**Edit: `src/config/settings.py`**
```python
INSTALLED_APPS = [
    ...
    'src.apps.products',
]
```

**Edit: `src/config/api_urls.py`**
```python
urlpatterns = [
    path('products/', include('src.apps.products.urls')),
]
```

### Step 9: Create Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 10: Write Tests

**File: `src/apps/products/factories.py`**
```python
import factory
from src.apps.products.models import Product

class ProductFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Product
    
    name = factory.Faker('word')
    slug = factory.Faker('slug')
    description = factory.Faker('text')
    price = factory.Faker('pydecimal', left_digits=5, right_digits=2, positive=True)
    stock = factory.Faker('random_int', min=0, max=1000)
```

**File: `src/apps/products/tests.py`**
```python
from django.test import TestCase
from src.apps.products.models import Product
from src.apps.products.services import ProductService
from src.apps.products.factories import ProductFactory
from src.shared.exceptions import ResourceNotFoundException

class ProductServiceTestCase(TestCase):
    def test_get_product_by_slug(self):
        product = ProductFactory(slug='test-product')
        service = ProductService()
        
        result = service.get_product_by_slug('test-product')
        assert result['name'] == product.name
    
    def test_get_product_not_found(self):
        service = ProductService()
        
        with self.assertRaises(ResourceNotFoundException):
            service.get_product_by_slug('non-existent')
    
    def test_search_products(self):
        ProductFactory(name='iPhone 15')
        ProductFactory(name='Samsung Galaxy')
        
        service = ProductService()
        results = service.search_products('iPhone')
        
        assert len(results) == 1
        assert results[0]['name'] == 'iPhone 15'
```

### Step 11: Test Endpoints

```bash
# Run tests
pytest src/apps/products/tests.py

# Start server
python manage.py runserver

# Test endpoints
curl http://localhost:8000/api/v1/products/
curl "http://localhost:8000/api/v1/products/search/?q=iPhone"
curl http://localhost:8000/api/v1/products/by_slug/test-product/
```

## Code Style & Standards {#code-style}

### Black Formatting
```bash
# Format code
black src/

# Check formatting
black --check src/
```

### Flake8 Linting
```bash
# Check style
flake8 src/

# Ignore certain rules
flake8 src/ --ignore=E203,W503
```

### Type Hints
```python
from typing import Dict, List, Optional

def create_user(
    email: str,
    password: str,
    first_name: str
) -> Dict:
    """Create user with type hints."""
    ...

def get_users(active: bool = True) -> List[Dict]:
    """Get users."""
    ...

def get_user_by_id(user_id: str) -> Optional[Dict]:
    """Get user or None."""
    ...
```

### Docstrings
```python
class UserService:
    """Service for user operations."""
    
    def create_user(self, email: str, password: str) -> Dict:
        """
        Create a new user.
        
        Args:
            email: User email address
            password: User password (minimum 8 characters)
        
        Returns:
            Dictionary containing user data
        
        Raises:
            ValidationException: If email already exists
        """
        ...
```

## Testing Guidelines {#testing}

### Unit Tests
```python
# Test services in isolation
class TestUserService:
    def test_create_user(self):
        service = UserService()
        result = service.create_user('test@example.com', 'password123')
        assert result['email'] == 'test@example.com'
```

### Integration Tests
```python
# Test API endpoints
class TestUserAPI:
    def test_create_user_endpoint(self, client):
        response = client.post('/api/v1/users/', {
            'email': 'test@example.com',
            'password': 'password123'
        })
        assert response.status_code == 201
```

### Run Tests
```bash
# All tests
pytest

# Specific file
pytest src/apps/users/tests.py

# With coverage
pytest --cov=src

# Generate HTML report
pytest --cov=src --cov-report=html

# Watch for changes
ptw  # requires pytest-watch
```

## Deployment {#deployment}

### 1. Prepare for Production

```bash
# Collect static files
python manage.py collectstatic

# Check for issues
python manage.py check --deploy

# Create .env.production
cp .env.example .env.production

# Edit with production settings
nano .env.production
```

### 2. Using Gunicorn

```bash
# Install gunicorn
pip install gunicorn

# Run server
gunicorn src.config.wsgi:application --bind 0.0.0.0:8000

# With workers
gunicorn src.config.wsgi:application \
  --workers 4 \
  --bind 0.0.0.0:8000 \
  --access-logfile - \
  --error-logfile -
```

### 3. Using Docker

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    postgresql-client \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

# Run migrations
RUN python manage.py migrate

# Create superuser (optional)
# RUN python manage.py createsuperuser ...

CMD ["gunicorn", "src.config.wsgi:application", "--bind", "0.0.0.0:8000"]
```

### 4. Using Docker Compose

```yaml
version: '3.9'

services:
  db:
    image: postgres:15
    environment:
      POSTGRES_DB: django_db
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: postgres
    ports:
      - "5432:5432"
  
  redis:
    image: redis:7
    ports:
      - "6379:6379"
  
  web:
    build: .
    ports:
      - "8000:8000"
    depends_on:
      - db
      - redis
    environment:
      DB_NAME: django_db
      DB_USER: postgres
      DB_PASSWORD: postgres
      DB_HOST: db
      REDIS_URL: redis://redis:6379/0
```

## Troubleshooting {#troubleshooting}

### Database Issues

```bash
# Check migrations
python manage.py showmigrations

# Revert migration
python manage.py migrate app_name 0001

# Reset database
python manage.py migrate zero
python manage.py migrate
```

### Port Already in Use

```bash
# Find process using port 8000
lsof -i :8000

# Kill process
kill -9 <PID>

# Or use different port
python manage.py runserver 8001
```

### Redis Connection Error

```bash
# Check if Redis is running
redis-cli ping

# Start Redis
redis-server

# On Ubuntu
sudo service redis-server start
```

### Import Errors

```bash
# Reinstall in development mode
pip install -e .

# Verify PYTHONPATH
echo $PYTHONPATH

# Add to PYTHONPATH
export PYTHONPATH=/home/ubuntu/Documents/code_base_django:$PYTHONPATH
```

### Static Files Issues

```bash
# Collect static files
python manage.py collectstatic --clear --noinput

# Check static files location
ls -la staticfiles/
```

## Additional Resources

- [Django Docs](https://docs.djangoproject.com/)
- [DRF Docs](https://www.django-rest-framework.org/)
- [Django Best Practices](https://docs.djangoproject.com/en/4.2/misc/design-philosophies/)
- [Two Scoops of Django](https://www.feldroy.com/books/two-scoops-of-django-3-x)
