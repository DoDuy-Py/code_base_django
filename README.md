# Django Backend Project

Một dự án Django backend chuyên nghiệp, được xây dựng theo các nguyên tắc SOLID và Design Patterns chuẩn.

**👉 [Start here: INDEX.md](INDEX.md)** - Navigation guide to all documentation

## Cấu trúc dự án

```
.
├── src/                          # Mã nguồn ứng dụng
│   ├── config/                   # Cấu hình Django
│   │   ├── settings.py          # Cài đặt chính
│   │   ├── urls.py              # URL routing chính
│   │   ├── api_urls.py          # API URLs
│   │   ├── wsgi.py              # WSGI config
│   │   ├── asgi.py              # ASGI config
│   │   └── celery.py            # Celery config
│   │
│   ├── apps/                     # Các ứng dụng Django
│   │   └── users/               # Users app (example)
│   │       ├── models.py        # Models
│   │       ├── views.py         # ViewSets
│   │       ├── serializers.py   # DRF Serializers
│   │       ├── services.py      # Business Logic
│   │       ├── repositories.py  # Data Access Layer
│   │       ├── urls.py          # App URLs
│   │       └── tests.py         # Tests
│   │
│   └── shared/                   # Utilities chia sẻ
│       ├── exceptions/          # Custom exceptions
│       ├── middleware/          # Custom middleware
│       ├── utils/               # Utility functions
│       ├── models.py            # Base models
│       ├── services.py          # Base services
│       ├── repositories.py      # Base repositories
│       ├── serializers.py       # Base serializers
│       └── pagination.py        # Pagination classes
│
├── tests/                        # Test files
├── logs/                         # Log files
├── manage.py                     # Django management script
└── requirements.txt              # Python dependencies
```

## Nguyên tắc SOLID

### 1. **S - Single Responsibility Principle (SRP)**
- **Models**: Chỉ định nghĩa cấu trúc dữ liệu
- **Services**: Chứa tất cả business logic
- **Repositories**: Xử lý tất cả database operations
- **Serializers**: Chỉ chịu trách nhiệm validation và serialization
- **Views**: Chỉ xử lý HTTP requests/responses

### 2. **O - Open/Closed Principle (OCP)**
- Sử dụng abstract base classes (`BaseService`, `BaseRepository`)
- Dễ dàng mở rộng mà không cần sửa code hiện tại

### 3. **L - Liskov Substitution Principle (LSP)**
- Các subclass có thể thay thế base class mà không break functionality

### 4. **I - Interface Segregation Principle (ISP)**
- Tách biệt interfaces thành các phần nhỏ hơn
- Clients chỉ depend on interfaces mà chúng cần

### 5. **D - Dependency Inversion Principle (DIP)**
- High-level modules không depend on low-level modules
- Cả hai depend on abstractions
- Ví dụ: Views depend on Services, Services depend on Repositories

## Design Patterns

### 1. **Repository Pattern**
Tách biệt business logic từ data access logic:
```python
# repository cung cấp interface để access data
repository = UserRepository()
user = repository.get_by_id(user_id)
```

### 2. **Service Layer Pattern**
Chứa business logic, không phụ thuộc vào web framework:
```python
# service xử lý business logic
service = UserService()
user_data = service.create_user(email, password, first_name, last_name)
```

### 3. **ViewSet Pattern**
RESTful API endpoints với Django REST Framework

### 4. **Factory Pattern**
Tạo test objects một cách dễ dàng:
```python
user = UserFactory(email='test@example.com')
```

### 5. **Middleware Pattern**
Xử lý cross-cutting concerns (logging, exception handling, etc)

## Setup & Installation

### 1. Clone hoặc tải dự án
```bash
cd /home/ubuntu/Documents/code_base_django
```

### 2. Tạo và kích hoạt virtual environment
```bash
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# hoặc
.venv\\Scripts\\activate  # Windows
```

### 3. Cài đặt dependencies
```bash
pip install -r requirements.txt
```

### 4. Tạo file .env
```bash
cp .env.example .env
# Chỉnh sửa .env với cấu hình của bạn
```

### 5. Chạy migrations
```bash
python manage.py migrate
```

### 6. Tạo superuser
```bash
python manage.py createsuperuser
```

### 7. Chạy development server
```bash
python manage.py runserver
```

## Development Commands

### Database Migrations
```bash
# Tạo migrations
python manage.py makemigrations

# Áp dụng migrations
python manage.py migrate

# Xem SQL của migration
python manage.py sqlmigrate app_name migration_name
```

### Running Tests
```bash
# Chạy tất cả tests
pytest

# Chạy tests của một app
pytest src/apps/users/

# Chạy với coverage report
pytest --cov=src
```

### Code Quality
```bash
# Format code với black
black src/

# Lint code với flake8
flake8 src/

# Check type hints
mypy src/
```

### Celery (Async Tasks)
```bash
# Chạy Celery worker
celery -A src.config worker -l info

# Chạy Celery beat (periodic tasks)
celery -A src.config beat -l info
```

## Cách tạo App mới

### 1. Tạo folder app
```bash
mkdir -p src/apps/products
mkdir src/apps/products/migrations
```

### 2. Tạo files cơ bản
```
src/apps/products/
├── __init__.py
├── apps.py          # App config
├── models.py        # Models
├── serializers.py   # Serializers
├── repositories.py  # Repository
├── services.py      # Services
├── views.py         # ViewSets
├── urls.py          # URLs
├── admin.py         # Admin
├── factories.py     # Test factories
└── tests.py         # Tests
```

### 3. Template cho models.py
```python
from django.db import models
from src.shared.models import UUIDModel

class Product(UUIDModel):
    name = models.CharField(max_length=255)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    
    class Meta:
        db_table = 'products'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.name
```

### 4. Template cho services.py
```python
from src.shared.services import Service
from src.apps.products.repositories import ProductRepository

class ProductService(Service):
    def __init__(self):
        self.repository = ProductRepository()
    
    def get_products_by_price_range(self, min_price, max_price):
        # Business logic
        products = self.repository.filter(price__gte=min_price, price__lte=max_price)
        return [self._serialize(p) for p in products]
    
    def _serialize(self, product):
        return {
            'id': product.id,
            'name': product.name,
            'price': product.price,
        }
```

### 5. Đăng ký app trong settings.py
```python
INSTALLED_APPS = [
    ...
    'src.apps.products',
]
```

### 6. Thêm URLs
```python
# src/config/api_urls.py
urlpatterns = [
    path('users/', include('src.apps.users.urls')),
    path('products/', include('src.apps.products.urls')),
]
```

## Best Practices

### 1. Luôn sử dụng Services cho business logic
- Không đặt logic phức tạp trong Views
- Services có thể tái sử dụng từ tasks, management commands, etc

### 2. Sử dụng Repositories cho database operations
- Dễ dàng mock trong tests
- Dễ dàng thay đổi database implementation

### 3. Write Tests
```python
# Viết tests cho services, repositories, models
class UserServiceTestCase(TestCase):
    def test_create_user(self):
        service = UserService()
        user_data = service.create_user(...)
        assert user_data['email'] == '...'
```

### 4. Validate trong Serializers
```python
class UserCreateSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    
    def validate_password(self, value):
        if not any(c.isupper() for c in value):
            raise serializers.ValidationError("Password must contain uppercase")
        return value
```

### 5. Sử dụng Permissions
```python
class UserViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    
    def get_permissions(self):
        if self.action == 'create':
            return [AllowAny()]
        return super().get_permissions()
```

### 6. Error Handling
```python
try:
    user = service.get_user_by_email(email)
except ResourceNotFoundException as e:
    return Response({'error': e.code}, status=404)
```

## Deployment

### Production Checklist
- [ ] Set `DEBUG = False` in .env
- [ ] Set proper `SECRET_KEY`
- [ ] Configure `ALLOWED_HOSTS`
- [ ] Use PostgreSQL instead of SQLite
- [ ] Set up Redis for caching
- [ ] Configure email settings
- [ ] Run `collectstatic` for static files
- [ ] Set up HTTPS/SSL
- [ ] Configure logging
- [ ] Set up Celery workers
- [ ] Use gunicorn for WSGI server
- [ ] Use nginx as reverse proxy

### Docker Deployment
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["gunicorn", "src.config.wsgi:application", "--bind", "0.0.0.0:8000"]
```

## Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [SOLID Principles](https://en.wikipedia.org/wiki/SOLID)
- [Design Patterns](https://refactoring.guru/design-patterns)
- [Repository Pattern](https://docs.microsoft.com/en-us/dotnet/architecture/microservices/microservice-ddd-cqrs-patterns/infrastructure-persistence-layer-design)

## License

MIT License
