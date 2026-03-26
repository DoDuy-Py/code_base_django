"""
ARCHITECTURE.md - Kiến trúc ứng dụng chi tiết
"""

# Kiến trúc Ứng dụng Django

## Tổng quan

Dự án này được xây dựng theo **Layered Architecture** (kiến trúc phân tầng) kết hợp với các nguyên tắc **SOLID** và **Design Patterns**.

```
┌─────────────────────────────────────┐
│      HTTP Request (REST API)        │
├─────────────────────────────────────┤
│  ViewSet Layer (Request/Response)   │  <-- HTTP handling
├─────────────────────────────────────┤
│  Serializer Layer (Validation)      │  <-- Data validation & serialization
├─────────────────────────────────────┤
│  Service Layer (Business Logic)     │  <-- Core business logic
├─────────────────────────────────────┤
│  Repository Layer (Data Access)     │  <-- Database operations
├─────────────────────────────────────┤
│  Model Layer (Data Structure)       │  <-- Database models
├─────────────────────────────────────┤
│        Database (PostgreSQL)        │
└─────────────────────────────────────┘
```

## Chi tiết các Layer

### 1. **Presentation Layer (Views)**

**Trách nhiệm:**
- Xử lý HTTP requests
- Gọi đúng serializers
- Gọi services để xử lý logic
- Trả về HTTP responses với status codes phù hợp

**Không nên:**
- Chứa business logic phức tạp
- Trực tiếp query database
- Xử lý validation

**Ví dụ:**
```python
class UserViewSet(viewsets.ModelViewSet):
    def create(self, request):
        serializer = UserCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        # Gọi service để xử lý logic
        service = UserService()
        user_data = service.create_user(**serializer.validated_data)
        
        return Response(user_data, status=201)
```

### 2. **Serializer Layer**

**Trách nhiệm:**
- Validate input data
- Convert objects to JSON (serialization)
- Convert JSON to objects (deserialization)
- Define field-level rules

**Không nên:**
- Chứa business logic
- Query database

**Ví dụ:**
```python
class UserCreateSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    
    class Meta:
        model = User
        fields = ['email', 'password', 'first_name', 'last_name']
    
    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError("Email already exists")
        return value
```

### 3. **Service Layer**

**Trách nhiệm:**
- Chứa tất cả business logic
- Orchestrate operations giữa repositories
- Validate business rules
- Không phụ thuộc vào HTTP/Framework
- Reusable từ views, management commands, tasks, etc

**Không nên:**
- Trực tiếp query database (sử dụng repositories)
- Xử lý HTTP concerns

**Ví dụ:**
```python
class UserService(Service):
    def __init__(self):
        self.repository = UserRepository()
    
    def create_user(self, email: str, password: str, **kwargs):
        # Validate business rules
        if self.repository.email_exists(email):
            raise ValidationException("Email already exists")
        
        # Call repository
        user = self.repository.create(email=email, **kwargs)
        user.set_password(password)
        user.save()
        
        # Return serialized data
        return self._serialize(user)
```

### 4. **Repository Layer**

**Trách nhiệm:**
- Encapsulate database operations
- Provide clean interface to access data
- Query abstraction
- Easy to mock in tests

**Không nên:**
- Chứa business logic
- Validate data

**Ví dụ:**
```python
class UserRepository(Repository):
    def __init__(self):
        super().__init__(User)
    
    def get_by_email(self, email: str):
        return self.filter(email=email).first()
    
    def email_exists(self, email: str) -> bool:
        return self.exists(email=email)
```

### 5. **Model Layer**

**Trách nhiệm:**
- Define data structure
- Database relationships
- Model methods (properties)
- Validation at model level

**Không nên:**
- Business logic (đặt trong services)
- Heavy computations

**Ví dụ:**
```python
class User(AbstractBaseUser, PermissionsMixin, UUIDModel):
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150)
    
    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}".strip()
```

## Luồng dữ liệu

### Create User Flow

```
1. HTTP POST /api/v1/users/
   ├─ Request: {"email": "user@example.com", "password": "..."}
   
2. UserViewSet.create()
   ├─ Validate request
   ├─ Call serializer
   └─ Call service
   
3. UserCreateSerializer.validate()
   ├─ Validate email format
   ├─ Check business rules
   └─ Return validated_data
   
4. UserService.create_user()
   ├─ Check if email exists (repository)
   ├─ Call repository.create()
   ├─ Set password
   └─ Return serialized data
   
5. UserRepository.create()
   ├─ Create User instance
   ├─ Save to database
   └─ Return instance
   
6. UserViewSet returns response
   └─ HTTP 201: {"id": "...", "email": "..."}
```

## Dependency Injection

```python
# BAD - Tight coupling
class UserViewSet(viewsets.ModelViewSet):
    def create(self, request):
        service = UserService()  # Hard to test, hard to replace
        ...

# GOOD - Loose coupling
class UserViewSet(viewsets.ModelViewSet):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.service = UserService()  # Can be injected
    
    def create(self, request):
        user_data = self.service.create_user(...)
```

## Testing Strategy

### Unit Tests - Service Layer
```python
class TestUserService:
    def test_create_user_success(self):
        service = UserService()
        user_data = service.create_user("test@example.com", "password123", ...)
        assert user_data['email'] == "test@example.com"
    
    def test_create_user_duplicate_email(self):
        service = UserService()
        with pytest.raises(ValidationException):
            service.create_user("existing@example.com", ...)
```

### Integration Tests - ViewSet
```python
class TestUserViewSet:
    def test_create_user_endpoint(self, client):
        response = client.post('/api/v1/users/', {
            'email': 'test@example.com',
            'password': 'password123'
        })
        assert response.status_code == 201
        assert response.data['email'] == 'test@example.com'
```

### Mock Repository
```python
class TestUserServiceWithMock:
    def test_with_mock_repository(self, mocker):
        mock_repo = mocker.Mock()
        mock_repo.email_exists.return_value = False
        
        service = UserService()
        service.repository = mock_repo
        
        service.create_user("test@example.com", "password")
        mock_repo.create.assert_called_once()
```

## Error Handling

### Custom Exceptions
```python
# src/shared/exceptions/__init__.py
class ValidationException(ApplicationException):
    """Raised when validation fails"""
    pass

class ResourceNotFoundException(ApplicationException):
    """Raised when resource not found"""
    pass
```

### Exception Handling Flow
```python
# Service raises exception
def create_user(self, email):
    if self.repository.email_exists(email):
        raise ValidationException("Email exists")

# View catches and handles
def create(self, request):
    try:
        user_data = self.service.create_user(email)
        return Response(user_data, status=201)
    except ValidationException as e:
        return Response({'error': e.code}, status=400)

# Or use DRF exception handler (automatic)
# Middleware catches unhandled exceptions
```

## Caching Strategy

```python
# Using Redis cache
from django.core.cache import cache

class UserService(Service):
    def get_user_by_email(self, email):
        cache_key = f"user:{email}"
        user = cache.get(cache_key)
        
        if not user:
            user = self.repository.get_by_email(email)
            cache.set(cache_key, user, timeout=300)  # 5 minutes
        
        return user
```

## Async Tasks (Celery)

```python
# src/apps/users/tasks.py
from celery import shared_task

@shared_task
def send_welcome_email(user_id):
    user = User.objects.get(id=user_id)
    # Send email asynchronously

# Service calls task
class UserService(Service):
    def create_user(self, email, **kwargs):
        user = self.repository.create(email=email, **kwargs)
        send_welcome_email.delay(user.id)
        return self._serialize(user)
```

## Performance Considerations

### Database Query Optimization
```python
# BAD - N+1 queries
users = User.objects.all()
for user in users:
    print(user.profile.bio)  # Query for each user

# GOOD - Prefetch related
users = User.objects.prefetch_related('profile')
for user in users:
    print(user.profile.bio)  # Already fetched
```

### Pagination
```python
# ViewSet automatically paginates
class UserViewSet(viewsets.ModelViewSet):
    pagination_class = StandardResultsSetPagination
    # Returns: {count, next, previous, results}
```

### Indexes
```python
class User(models.Model):
    email = models.EmailField(unique=True, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
```

## Checklist cho mỗi feature mới

- [ ] Tạo Model
- [ ] Tạo Migration
- [ ] Tạo Repository
- [ ] Tạo Service với business logic
- [ ] Tạo Serializer
- [ ] Tạo ViewSet
- [ ] Tạo URLs
- [ ] Viết Unit tests cho Service
- [ ] Viết Integration tests cho ViewSet
- [ ] Thêm vào Admin panel
- [ ] Update API documentation
- [ ] Add caching nếu cần
- [ ] Add Celery tasks nếu cần
